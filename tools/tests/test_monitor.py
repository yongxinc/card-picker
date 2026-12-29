import sys
import unittest
import json
from pathlib import Path
from copy import deepcopy
from unittest.mock import patch
from urllib.parse import urlsplit
from tempfile import TemporaryDirectory

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from monitor_benefits import (inventory, ranges, normalize, extract, renewal, watch_templates,
                              run, expiry, Fetcher, Redirect, safe_url, markdown)
from monitored_rules import (apply_updates, fingerprint, digest, official, HERE, write_cards)

DATA=json.loads((HERE.parent/'cards.json').read_text(encoding='utf-8'))
URL='https://www.cathay-cube.com.tw/official-test'
RULE={'sl':'a','r':2,'at':['*'],'pay':['card'],'lab':'回饋','s':'2026-07-01','e':'2026-12-31'}
CARD={'id':'x','b':'國泰世華','n':'測試卡','rules':[RULE],'src':[['銀行',URL]]}
FIX={'updated':'2026-12-26','cards':[CARD],'places':[],'questions':{}}
OLD=normalize('信用卡活動期間：115年7月1日至115年12月31日 一般消費回饋2%，每月上限100元。須完成登錄。'+('適用信用卡一般消費回饋。'*6))
NEW=OLD.replace('115年7月1日至115年12月31日','116年1月1日至116年6月30日')
WATCH=watch_templates(OLD,URL,CARD)[0]
WATCH={**WATCH,'approved':True}
DAY='2026-12-29'

class MonitorTests(unittest.TestCase):
    def test_inventory(self):
        i=inventory(DATA,DAY)
        self.assertEqual(i['reference'],'2027-01-01')
        # Actual current main baseline. Subsequent reviewed updates may reduce gaps.
        self.assertGreaterEqual(len(DATA['cards']),59)
        self.assertEqual(i['uncovered'],[])
        self.assertTrue(all(official(x['url'],x['banks']) for x in i['sources']))
        self.assertTrue(all(x['priority']==0 for x in i['sources'] if set(x['cards']) & set(i['no_active'])))
        self.assertEqual(len({x['url'] for x in i['sources']}),len(i['sources']))
    def test_day_ranges(self):
        self.assertEqual([(a,b) for _,a,b in ranges('115年12月31日～116年1月1日')],[('2026-12-31','2027-01-01')])
        self.assertEqual([(a,b) for _,a,b in ranges('2026/12/31 - 2027/01/01')],[('2026-12-31','2027-01-01')])
        self.assertEqual(list(ranges('2027/2/29～2027/3/1')),[])
        self.assertEqual(list(ranges('12/31～1/1')),[])
    def test_html_ignores_scripts(self):
        raw=('<html><script>evil</script><style>bad</style><p>'+OLD+'</p><a href="/news">活動公告</a></html>').encode()
        t,l=extract(raw,'text/html')
        self.assertNotIn('evil',t);self.assertNotIn('bad',t)
        self.assertIn(('/news','活動公告'),l)
    def test_unreadable(self):
        for raw in [b'<html><script>some Javascript</script></html>',b'<html>Access Denied</html>',b'abc']:
            with self.assertRaises(ValueError):extract(raw,'text/html')
    def test_pdf_no_text_is_not_confirmation(self):
        from pypdf import PdfWriter
        from io import BytesIO
        f=BytesIO()
        w=PdfWriter();w.add_blank_page(width=200,height=200);w.write(f)
        with self.assertRaises(ValueError):extract(f.getvalue(),'application/pdf')
    def test_allowlist(self):
        for u in ['https://www.cathay-cube.com.tw.evil.test','http://www.cathay-cube.com.tw','https://user@www.cathay-cube.com.tw','https://www.cathay-cube.com.tw:8888','https://127.0.0.1']:
            self.assertFalse(official(u,['國泰世華']))
        self.assertTrue(official(URL,['國泰世華']))
        with patch('socket.getaddrinfo',return_value=[(None,None,None,None,('127.0.0.1',443))]):
            with self.assertRaises(ValueError):safe_url(URL,['國泰世華'])
        with self.assertRaises(ValueError):Redirect(['國泰世華']).redirect_request(None,None,302,'',{},'https://evil.test')
    def test_watch_disabled_default(self):
        self.assertFalse(watch_templates(OLD,URL,CARD)[0]['approved'])
        self.assertIsNone(renewal({**WATCH,'approved':False},NEW,CARD,DAY))
    def test_exact_match(self):
        u=renewal(WATCH,NEW,CARD,DAY)
        self.assertEqual(u['rule'],{**RULE,'s':'2027-01-01','e':'2027-06-30'})
        self.assertEqual(u['source_sha'],digest(NEW))
        self.assertIsNone(renewal(WATCH,OLD,CARD,DAY))
        self.assertIsNone(renewal(WATCH,NEW.replace('2%','1%'),CARD,DAY))
        self.assertIsNone(renewal(WATCH,NEW.replace('須完成登錄','免登錄'),CARD,DAY))
        self.assertIsNone(renewal(WATCH,NEW+' 新活動',CARD,DAY))
    def test_append_history_and_idempotent(self):
        u=renewal(WATCH,NEW,CARD,DAY)
        cs,updated=apply_updates([CARD],set(),{},[u],'2026-12-26')
        self.assertEqual(cs[0]['rules'][0],RULE)
        self.assertEqual(CARD['rules'],[RULE])
        self.assertEqual(updated,DAY)
        self.assertEqual(len(cs[0]['rules']),2)
        self.assertEqual(apply_updates(cs,set(),{},[u],updated),(cs,updated))
        self.assertIsNone(renewal(WATCH,NEW,cs[0],DAY))
    def test_bad_update_rejected(self):
        u=renewal(WATCH,NEW,CARD,DAY)
        for x in [{**u,'approved':False},{**u,'old_rule_sha':'x'}, {**u,'source_url':'https://example.com'},
                  {**u,'rule':{**u['rule'],'r':3}}, {**u,'rule':{**u['rule'],'s':'2026-12-31'}},
                  {**u,'rule':{**u['rule'],'q':['unknown']}}, {**u,'rule':{**u['rule'],'r':float('nan')}}]:
            with self.assertRaises(ValueError):apply_updates([CARD],set(),{},[x],'2026-12-26')
        cs=[{**CARD,'rules':[RULE,{**RULE,'s':'2027-01-01','e':'2027-12-31','r':1}]}]
        with self.assertRaises(ValueError):apply_updates(cs,set(),{},[u],'2026-12-26')
    def test_reviewed_changed_terms(self):
        u=renewal(WATCH,NEW,CARD,DAY)
        u.update(method='human_reviewed',rule={**u['rule'],'r':1.5,'cap':300,'per':'月'})
        cs,_=apply_updates([CARD],set(),{},[u],DAY)
        self.assertEqual(cs[0]['rules'][1]['r'],1.5)
    def test_baseline_change_error_and_recovery(self):
        a,s,*_=run(FIX,DAY,{},[],[],lambda u,b:(OLD,[]))
        self.assertEqual(a['counts'],{'baseline':1});self.assertEqual(a['auto_candidates'],0)
        a,s,*_=run(FIX,DAY,s,[],[],lambda u,b:(NEW,[]))
        self.assertEqual(a['counts'],{'changed':1});self.assertTrue(a['sources'][0]['pending_review'])
        old=s['sources'][URL]['sha']
        def bad(*_):raise TimeoutError('fixture timeout')
        a,s,*_=run(FIX,DAY,s,[],[],bad)
        self.assertEqual(a['counts'],{'error':1});self.assertEqual(s['sources'][URL]['sha'],old)
        a,s,*_=run(FIX,DAY,s,[],[],lambda u,b:(NEW,[]))
        self.assertEqual(a['counts'],{'unchanged':1});self.assertTrue(a['sources'][0]['pending_review'])
        self.assertEqual(a['auto_candidates'],0)
    def test_auto_candidate(self):
        a,_,entries,cs,_,_=run(FIX,DAY,{},[WATCH],[],lambda u,b:(NEW,[]))
        self.assertEqual(a['auto_candidates'],1)
        self.assertEqual(len(entries),1);self.assertEqual(len(cs[0]['rules']),2)
    def test_discovery_only(self):
        a,*_=run(FIX,DAY,{},[],[],lambda u,b:(OLD,[('/new','優惠公告'),('https://evil.test','優惠')]))
        self.assertEqual([x['url'] for x in a['discovered_links']],['https://www.cathay-cube.com.tw/new'])
    def test_bounded_link_queue(self):
        a,s,*_=run(FIX,DAY,{},[],[],lambda u,b:(OLD,[('/credit/news','信用卡優惠公告'),('/card/login','信用卡優惠'),('https://evil.test/credit/card','優惠')]))
        self.assertEqual([x['url'] for x in s['discovery_queue']],['https://www.cathay-cube.com.tw/credit/news'])
        reads=[]
        def fetch(u,b):
            reads.append(u)
            return OLD, [('/credit/news','信用卡優惠公告')]
        a,s,*_=run(FIX,DAY,s,[],[],fetch)
        self.assertEqual(len(reads),2)
        self.assertEqual(a['auto_candidates'],0)
    def test_cross_year_expiry(self):
        for d,n in [('2026-12-01',30),('2026-12-24',7),('2026-12-30',1),('2026-12-31',0)]:
            self.assertEqual(expiry(FIX,d)[0]['days'],n)
            self.assertEqual(expiry(FIX,d)[0]['next_day_active'],0)
        self.assertEqual(expiry(FIX,'2027-01-01'),[])
        cs,_=apply_updates([CARD],set(),{},[renewal(WATCH,NEW,CARD,DAY)],DAY)
        self.assertEqual(expiry({**FIX,'cards':cs},'2026-12-31')[0]['next_day_active'],1)
    def test_builder_serialization(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'cards.json'
            write_cards(p,DATA['places'],DATA['questions'],DATA['cards'],DATA['updated'])
            self.assertEqual(p.read_bytes(),(HERE.parent/'cards.json').read_bytes())

if __name__=='__main__':unittest.main()
