#!/usr/bin/env python3
"""Official-page monitoring; artifacts are not published or merged automatically."""
import argparse
import collections
import html
import io
import ipaddress
import json
import re
import socket
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from datetime import date, datetime, timedelta
from html.parser import HTMLParser
from pathlib import Path
from zoneinfo import ZoneInfo
from monitored_rules import (HERE, active, official, fingerprint, digest, load,
                             apply_updates, write_cards, day, HOSTS)

UA = 'card-picker-benefit-monitor/1.0'
MAX = 8 * 1024 * 1024
RANGE = re.compile(r'(?<!\d)(?P<a>(?:20\d{2}|\d{2,3})\s*(?:年|[./-])\s*\d{1,2}\s*(?:月|[./-])\s*\d{1,2}\s*日?)\s*(?:至|到|起至|[~～－–—]|\s-\s)\s*(?P<b>(?:20\d{2}|\d{2,3})\s*(?:年|[./-])\s*\d{1,2}\s*(?:月|[./-])\s*\d{1,2}\s*日?)(?!\d)')
KW = re.compile(r'回饋|加碼|現金|優惠|活動|登錄|通路|上限|點數|里程|信用卡|\d\s*%')
ANN = re.compile(r'公告|最新消息|權益|優惠|活動|回饋|credit.?card|promotion|campaign|benefit',re.I)
# Only likely public credit-card announcement paths, not application/session links.
DISCOVER = re.compile(r'credit|card|activity|campaign|promotion|benefit|notice|news|\.pdf$',re.I)
PRIVATE_PATH = re.compile(r'login|logout|apply|application|oauth|session|token|auth|register|個人資料|登入|申辦',re.I)
BLOCK = re.compile(r'captcha|access denied|verify you are human|just a moment|請完成驗證|拒絕存取|機器人驗證',re.I)


def normalize(s):
    return ' '.join(unicodedata.normalize('NFKC', s).split())


def parse_day(s):
    y,m,d = map(int,re.findall(r'\d+',s))
    if y < 1000:
        y += 1911
    return date(y,m,d).isoformat()


def ranges(text):
    for m in RANGE.finditer(text):
        try:
            a,b = parse_day(m['a']),parse_day(m['b'])
            if a <= b:
                yield m,a,b
        except ValueError:
            pass


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts=[]; self.skip=[]; self.links=[]; self.anchor=None
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style','noscript','svg','template','head'):
            self.skip.append(tag)
        if self.skip: return
        if tag=='a':
            self.anchor=[dict(attrs).get('href',''),[]]
        if tag in ('p','div','br','li','tr','td','th','h1','h2','h3','section','article'):
            self.parts.append('\n')
    def handle_endtag(self, tag):
        if self.skip:
            if tag == self.skip[-1]: self.skip.pop()
            return
        if tag=='a' and self.anchor:
            self.links.append((self.anchor[0],normalize(' '.join(self.anchor[1])))); self.anchor=None
        if tag in ('p','div','li','tr','td','th','h1','h2','h3','section','article'):
            self.parts.append('\n')
    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data+' ')
            if self.anchor: self.anchor[1].append(data)


def extract(raw, mime, encoding='utf-8'):
    if raw.startswith(b'%PDF-') or mime=='application/pdf':
        from pypdf import PdfReader
        reader=PdfReader(io.BytesIO(raw))
        if len(reader.pages)>80: raise ValueError('PDF exceeds 80 pages; manual check')
        text=normalize(' '.join(p.extract_text() or '' for p in reader.pages))
        links=[]
    elif mime in ('text/html','application/xhtml+xml','text/plain'):
        s=raw.decode(encoding,errors='replace')
        if mime=='text/plain': text=normalize(s); links=[]
        else:
            p=Page(); p.feed(s); text=normalize(''.join(p.parts)); links=p.links
    else: raise ValueError('unsupported content type '+mime)
    if len(text)<100 or not KW.search(text) or BLOCK.search(text[:1000]):
        raise ValueError('unreadable, blocked or JS-only benefit page')
    if '\ufffd' in text[:1000]: raise ValueError('invalid text encoding')
    return text,links


def safe_url(url,banks):
    if not official(url,banks): raise ValueError('not allowed official HTTPS URL')
    # Prevent redirects or allow-listed names resolving to private infrastructure.
    u=urllib.parse.urlsplit(url)
    ips=socket.getaddrinfo(u.hostname,u.port or 443,type=socket.SOCK_STREAM)
    if not ips or any(not ipaddress.ip_address(x[4][0]).is_global for x in ips):
        raise ValueError('non-public DNS result')


class Redirect(urllib.request.HTTPRedirectHandler):
    def __init__(self,banks): self.banks=banks
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        safe_url(newurl,self.banks)
        raise ValueError('redirected; review and add canonical official URL: '+newurl[:160])


class Fetcher:
    def __init__(self): self.robots={}; self.last={}
    def raw(self,url,banks,limit=MAX,redirect=False):
        safe_url(url,banks)
        host=urllib.parse.urlsplit(url).netloc
        time.sleep(max(0,1-(time.monotonic()-self.last.get(host,0))))
        self.last[host]=time.monotonic()
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),Redirect(banks))
        req=urllib.request.Request(url,headers={'User-Agent':UA,'Accept':'text/html,application/pdf,text/plain'})
        with opener.open(req,timeout=10) as res:
            safe_url(res.url,banks)
            if res.url != url and not redirect:
                raise ValueError('redirected; review and add canonical official URL')
            raw=res.read(limit+1)
            if len(raw)>limit: raise ValueError('response too large')
            return raw,res.headers.get_content_type(),res.headers.get_content_charset() or 'utf-8'
    def __call__(self,url,banks):
        u=urllib.parse.urlsplit(url); origin=u.scheme+'://'+u.netloc
        if origin not in self.robots:
            rp=urllib.robotparser.RobotFileParser()
            try:
                raw,_,_=self.raw(origin+'/robots.txt',banks,256*1024)
                rp.parse(raw.decode('utf-8',errors='replace').splitlines())
            except urllib.error.HTTPError as e:
                if e.code==404: rp.parse([])
                else: raise ValueError('robots.txt unavailable: '+str(e.code))
            self.robots[origin]=rp
        rp=self.robots[origin]
        if not rp.can_fetch(UA,url): raise ValueError('robots.txt disallows monitoring')
        delay=rp.crawl_delay(UA) or rp.crawl_delay('*') or 1
        if delay>30: raise ValueError('robots crawl delay requires manual review')
        time.sleep(max(0,delay-(time.monotonic()-self.last.get(u.netloc,0))))
        return extract(*self.raw(url,banks))


def inventory(data, asof):
    # Prioritize the next calendar transition and cards without effective rules.
    d=date.fromisoformat(asof)
    jan=date(d.year+1,1,1)
    ref=jan.isoformat() if (jan-d).days<=31 else (d+timedelta(days=1)).isoformat()
    cutoff=(d+timedelta(days=30)).isoformat()
    gaps=[]; exp=[]; src={}; uncovered=[]
    for c in data['cards']:
        missing=not any(active(r,ref) for r in c['rules'])
        soon=[r for r in c['rules'] if asof<=r.get('e','')<=cutoff]
        if missing:gaps.append(c['id'])
        if soon:exp.append(c['id'])
        urls={s[1] for s in c['src'] if official(s[1],[c['b']])}
        if not urls:uncovered.append(c['id'])
        for url in urls:
            row=src.setdefault(url,{'url':url,'banks':set(),'cards':set(),'priority':2})
            row['banks'].add(c['b']);row['cards'].add(c['id'])
            row['priority']=min(row['priority'],0 if missing else 1 if soon else 2)
    return {'as_of':asof,'reference':ref,'no_active':gaps,'expiring':exp,'uncovered':uncovered,
            'sources':sorted([{**r,'banks':sorted(r['banks']),'cards':sorted(r['cards'])}
                              for r in src.values()],key=lambda r:(r['priority'],r['url']))}


def renewal(w, text, card, asof):
    """Exact whole-page date-only replacement with one pre-reviewed range.
    No fuzzy matching, no automatic rates/eligibility extraction."""
    if w.get('approved') is not True or not w.get('id') or not official(w.get('source_url'),[card['b']]):
        return None
    old=next((r for r in card['rules'] if fingerprint(r)==w.get('old_rule_sha')),None)
    if not old or not old.get('e') or w.get('old_end')!=old['e']:return None
    matches=[]
    for m,a,b in ranges(text):
        if a<=old['e'] or b<asof or (date.fromisoformat(b)-date.fromisoformat(a)).days>730 or (date.fromisoformat(b)-date.fromisoformat(asof)).days>1095:continue
        masked=text[:m.start()]+'[BENEFIT_DATE_RANGE]'+text[m.end():]
        if digest(masked)==w.get('masked_sha'): matches.append((m,a,b))
    if len(matches)!=1:return None
    m,a,b=matches[0]
    r={**old,'s':a,'e':b}
    if r in card['rules']:return None
    return {'method':'exact_renewal','approved':True,'card_id':card['id'],
            'old_rule_sha':w['old_rule_sha'],'source_url':w['source_url'],
            'source_sha':digest(text),'masked_sha':w['masked_sha'],'watch_id':w['id'],
            'verified_at':asof,'evidence':text[max(0,m.start()-65):m.end()+65],
            'rule':r}


def watch_templates(text, url, card):
    # A template is not evidence that the page describes this exact rule.
    # Maintainer must inspect full page and explicitly approve it.
    out=[]
    for m,a,b in ranges(text):
        context=text[max(0,m.start()-100):m.end()+100]
        if not KW.search(context):continue
        for r in card['rules']:
            if r.get('e')!=b or (r.get('s') and r['s']!=a):continue
            mask=digest(text[:m.start()]+'[BENEFIT_DATE_RANGE]'+text[m.end():])
            out.append({'id':digest(card['id']+fingerprint(r)+url+mask)[:24],
                        'approved':False,'card_id':card['id'],'old_rule_sha':fingerprint(r),
                        'source_url':url,'old_end':b,'masked_sha':mask,'evidence':context[:250],
                        'rule_label':r['lab'],'rule_rate':r['r']})
    return out[:30]


def expiry(data, asof):
    d=date.fromisoformat(asof); out=[]
    for c in data['cards']:
        grouped=collections.defaultdict(list)
        for r in c['rules']:
            if not r.get('e'):continue
            n=(date.fromisoformat(r['e'])-d).days
            if n in (30,7,1,0):grouped[r['e']].append(r)
        for e,rs in grouped.items():
            nextday=(date.fromisoformat(e)+timedelta(days=1)).isoformat()
            out.append({'card_id':c['id'],'name':c['b']+' '+c['n'],'end':e,
                        'days':(date.fromisoformat(e)-d).days,'rules':len(rs),
                        'next_day_active':sum(active(r,nextday) for r in c['rules'])})
    return sorted(out,key=lambda r:(r['days'],r['card_id']))


def dump(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def run(data,asof,state,watches,entries,fetch):
    inv=inventory(data,asof); byid={c['id']:c for c in data['cards']}
    oldstate=state.get('sources',{}); newstate={}; results=[]; candidates=[]; templates=[]
    ack={x['url']:x['sha'] for x in load(HERE/'monitor_ack.json','acknowledged')}
    discoveries=[]; rejected=[]
    # Approved official sources that are not in original source list are also monitored.
    sources={s['url']:s for s in inv['sources']}
    for x in load(HERE/'announcement_sources.json','sources'):
        c=byid.get(x.get('card_id')); url=x.get('url')
        if not c or not official(url,[c['b']]):raise ValueError('invalid announcement source')
        o=sources.setdefault(url,{'url':url,'banks':[],'cards':[],'priority':0 if c['id'] in inv['no_active'] else 1})
        o['banks']=sorted(set(o['banks']+[c['b']]))
        o['cards']=sorted(set(o['cards']+[c['id']]))
    for w in watches:
        c=byid.get(w.get('card_id')); url=w.get('source_url')
        if c and w.get('approved') is True and official(url,[c['b']]):
            if url not in sources:
                sources[url]={'url':url,'banks':[c['b']],'cards':[c['id']],'priority':0}
            else:
                sources[url]['cards']=sorted(set(sources[url]['cards']+[c['id']]))
                sources[url]['banks']=sorted(set(sources[url]['banks']+[c['b']]))
    # At most 20 extra same-bank links discovered on primary pages on prior runs.
    # They are monitoring targets, never accepted as evidence for a rule without review.
    queued={}
    for x in state.get('discovery_queue',[])[:20]:
        url=x.get('url'); source=sources.get(x.get('from'))
        if source and url not in sources and official(url,source['banks']):
            queued[url]={**source,'url':url,'discovered_from':x['from']}
    all_sources={**sources,**queued}
    for s in sorted(all_sources.values(),key=lambda s:(s['priority'],s['url'])):
        url=s['url']; prev=oldstate.get(url,{})
        try:
            text,links=fetch(url,s['banks']); sha=digest(text)
            status='baseline' if not prev.get('sha') else ('unchanged' if prev['sha']==sha else 'changed')
            signals=sorted(set((a,b) for _,a,b in ranges(text)))[:40]
            prior={tuple(x) for x in prev.get('ranges',[])}
            new_ranges=[list(x) for x in signals if x not in prior]
            pending=(status=='changed' or bool(prev.get('pending'))) and ack.get(url)!=sha
            newstate[url]={'sha':sha,'last_success':asof,'pending':pending,'error':None,'ranges':signals}
            results.append({**s,'status':status,'pending_review':pending,'sha':sha,'last_success':asof,
                            'prior_sha':prev.get('sha'),'explicit_ranges_added':new_ranges if status!='unchanged' else []})
            for w in watches:
                if w.get('source_url')==url and w.get('card_id') in s['cards']:
                    try:
                        candidate=renewal(w,text,byid[w['card_id']],asof)
                        if candidate:candidates.append(candidate)
                    except (ValueError,KeyError,TypeError) as e:
                        rejected.append({'url':url,'reason':str(e)[:160]})
            if status!='unchanged' or pending:
                for cid in s['cards']:templates.extend(watch_templates(text,url,byid[cid]))
                # Collect links on every successful primary fetch; one hop only.
            if url in sources:
                for href,label in links:
                    try:target=urllib.parse.urljoin(url,href).split('#')[0]
                    except (ValueError,TypeError):continue
                    if target not in sources and official(target,s['banks']) and ANN.search(label+' '+target):
                        u=urllib.parse.urlsplit(target)
                        can_queue=bool(DISCOVER.search(u.path) and not PRIVATE_PATH.search(u.path+' '+u.query+' '+label)
                                       and len(target)<500 and not u.query)
                        discoveries.append({'url':target,'label':label[:100],'from':url,'auto_monitor':can_queue})
        except Exception as e:
            msg=normalize(str(e))[:220]
            newstate[url]={**prev,'error':msg}
            results.append({**s,'status':'error','error':msg,'new_error':not bool(prev.get('error')),'last_success':prev.get('last_success'),
                            'pending_review':bool(prev.get('pending'))})
    # Validate all candidates one by one against the full published rule set.
    places={p['id'] for cat in data['places'] for p in cat['p']}
    out=[]; cards=data['cards']; updated=data['updated']
    for c in candidates:
        try:
            if any(c['card_id']==x['card_id'] and c['rule']==x['rule'] for x in out):continue
            cards,updated=apply_updates(cards,places,data['questions'],[c],updated)
            out.append(c)
        except (ValueError,KeyError,TypeError) as e:
            rejected.append({'url':c['source_url'],'reason':str(e)[:160]})
    alerts=expiry(data,asof)
    today_gaps=[c['id'] for c in data['cards'] if not any(active(r,asof) for r in c['rules'])]
    new_gaps=sorted(set(today_gaps)-set(state.get('today_no_active',[])))
    report={'version':1,'checked_at':datetime.now(ZoneInfo('Asia/Taipei')).isoformat(timespec='seconds'),
            'as_of':asof,'reference':inv['reference'],'no_active':inv['no_active'],
            'uncovered':inv['uncovered'],'sources':results,'expiry':alerts,'auto_candidates':len(out),
            'today_no_active':today_gaps,'new_today_gaps':new_gaps,
            'rejected':rejected,'discovered_links':list({x['url']:x for x in discoveries}.values())[:100],
            'counts':dict(collections.Counter(x['status'] for x in results))}
    # Preserve previously selected links while the parent page is inaccessible;
    # drop them when a successfully read parent no longer links the URL.
    failed={x['url'] for x in results if x['status']=='error'}
    queue={x['url']:x for x in state.get('discovery_queue',[]) if x.get('from') in failed}
    queue.update({x['url']:x for x in discoveries if x['auto_monitor']})
    queue=sorted(queue.values(),key=lambda x:(sources.get(x['from'],{}).get('priority',2),x['url']))[:20]
    return report,{'version':1,'sources':newstate,'discovery_queue':queue,'today_no_active':today_gaps},entries+out,cards,updated,templates[:500]


def markdown(report):
    c=report['counts']; lines=['# 銀行公告監測 '+report['as_of'],'',
      f"來源 {len(report['sources'])}；首次 {c.get('baseline',0)}、異動 {c.get('changed',0)}、未變 {c.get('unchanged',0)}、失敗 {c.get('error',0)}。",
      f"參考日 {report['reference']}：{len(report['no_active'])} 張卡無有效建檔規則。自動更新候選 {report['auto_candidates']} 筆。",
      f"今天無有效建檔規則：{len(report['today_no_active'])} 張（本次新增 {len(report['new_today_gaps'])} 張）。",
      '未變更／讀取失敗不代表優惠延續；異動只是待查證訊號。','', '## 到期提醒（30／7／1／0 天）']
    lines.extend(f"- {r['name']}：{r['end']}（剩 {r['days']} 天，{r['rules']} 條；次日有效規則 {r['next_day_active']} 條）" for r in report['expiry'])
    lines+=['','## 待人工查證的新出現完整日期區間（不是優惠更新）']
    for s in report['sources']:
        if s.get('explicit_ranges_added'):
            lines.append('- '+s['url']+'：'+', '.join(' ～ '.join(x) for x in s['explicit_ranges_added'][:8]))
    lines+=['','## 來源查核']
    lines.extend(f"- {', '.join(s['cards'])} · {s['status']} · {s['url']}" + (' · '+s['error'] if s['status']=='error' else '') for s in report['sources'])
    return '\n'.join(lines)+'\n'


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--as-of',default=datetime.now(ZoneInfo('Asia/Taipei')).date().isoformat())
    p.add_argument('--inventory',action='store_true')
    p.add_argument('--out',type=Path,default=HERE.parent/'monitor-report')
    p.add_argument('--state',type=Path,default=HERE.parent/'.monitor-cache/state.json')
    args=p.parse_args(); day(args.as_of)
    data=json.loads((HERE.parent/'cards.json').read_text(encoding='utf-8'))
    if args.inventory: print(json.dumps(inventory(data,args.as_of),ensure_ascii=False,indent=2));return
    state=json.loads(args.state.read_text(encoding='utf-8')) if args.state.exists() else {}
    entries=load(HERE/'verified_updates.json','updates');watches=load(HERE/'renewal_watch.json','watches')
    report,state,new,cards,updated,templates=run(data,args.as_of,state,watches,entries,Fetcher())
    dump(args.state,state);dump(args.out/'monitor-status.json',report)
    dump(args.out/'watch-templates.json',{'version':1,'watches':templates})
    (args.out/'report.md').write_text(markdown(report),encoding='utf-8')
    dump(args.out/'candidate/tools/verified_updates.json',{'version':1,'updates':new})
    write_cards(args.out/'candidate/cards.json',data['places'],data['questions'],cards,updated)
    print(markdown(report))


if __name__=='__main__':main()
