#!/usr/bin/env python3
"""產生 stores.json：新竹地區的店家座標，給「附近」功能使用。

用法（在專案最外層執行，需要網路，不用安裝套件）：
  python3 tools/build_stores.py
  python3 tools/build_stores.py --from 已下載的檔案.json   # 不連網，改讀檔案

資料來源是 OpenStreetMap（ODbL 授權，網頁上要標示來源）。
一次查詢就會把整個地區抓回來，請不要設成頻繁自動執行，一兩個月更新一次就夠。
"""
import datetime, json, pathlib, re, sys, time, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
AREA = '新竹縣市'
BBOX = (24.65, 120.86, 24.95, 121.15)          # 南、西、北、東
SERVERS = ['https://overpass-api.de/api/interpreter', 'https://overpass.private.coffee/api/interpreter']
QUERY = """[out:json][timeout:90];
(
  nwr["shop"]["name"]({b});
  nwr["amenity"~"^(restaurant|fast_food|cafe|fuel|cinema|karaoke_box)$"]["name"]({b});
  nwr["amenity"="fuel"]["brand"]({b});
  nwr["railway"="station"]["name"]({b});
);
out center tags;""".replace('{b}', ','.join(map(str, BBOX)))

# (地點 id, 名稱或品牌要符合的字, 限定的標籤)。由上往下比對，先符合的先用
FOOD = {'restaurant', 'fast_food', 'cafe'}
RULES = [
    ('costcogas', r'costco|好市多', {'fuel'}),
    ('cpc', r'中油|\bcpc\b', {'fuel'}),
    ('npc', r'全國加油', {'fuel'}),
    ('fpcc', r'台塑|formosa', {'fuel'}),
    ('711', r'7-?\s?eleven|7-11|統一超商', {'convenience'}),
    ('fami', r'全家|family\s?mart', {'convenience'}),
    ('hilife', r'萊爾富|hi-?life', {'convenience'}),
    ('okm', r'^ok\b|ok\s?mart|ok超商|ok便利', {'convenience'}),
    ('rt', r'大全聯|大潤發|rt-?mart', {'supermarket', 'hypermarket', 'wholesale', 'department_store', 'mall'}),
    ('px', r'全聯|px\s?mart', {'supermarket', 'convenience'}),
    ('wan', r'萬家福|樂家康|家樂福|carrefour', {'supermarket', 'hypermarket', 'department_store', 'convenience', 'mall'}),
    ('costco', r'costco|好市多', {'supermarket', 'hypermarket', 'wholesale', 'department_store'}),
    ('amart', r'愛買|a\.?mart', {'supermarket', 'hypermarket', 'department_store'}),
    ('simple', r'美廉社|simple\s?mart', {'supermarket', 'convenience'}),
    ('lopia', r'lopia|樂比亞', {'supermarket'}),
    ('watsons', r'屈臣氏|watsons', None),
    ('cosmed', r'康是美|cosmed', None),
    ('poya', r'寶雅|poya', None),
    ('mcd', r'麥當勞|mcdonald', FOOD),
    ('sbux', r'星巴克|starbucks', FOOD | {'coffee'}),
    ('louisa', r'路易[.．・·‧•\s]?莎|louisa', FOOD | {'coffee'}),
    ('sushiro', r'壽司郎|sushiro', FOOD),
    ('wowprime', r'王品牛排|西堤|陶板屋|石二鍋|夏慕尼|品田牧場|藝奇|青花驕|享鴨|和牛涮|尬鍋|肉次方|12\s?mini|原燒', FOOD),
    ('vieshow', r'威秀|vieshow', {'cinema'}),
    ('ambass', r'國賓', {'cinema'}),
    ('skcinema', r'新光影城', {'cinema'}),
    ('showcinema', r'秀泰', {'cinema'}),
    ('cashbox', r'錢櫃|cashbox', {'karaoke_box'}),
    ('holiday', r'好樂迪|holiday\s?ktv', {'karaoke_box'}),
    ('bigcity', r'巨城|big\s?city', {'mall', 'department_store'}),
    ('skm', r'新光三越', {'mall', 'department_store'}),
    ('sogo', r'sogo', {'mall', 'department_store'}),
    ('feds', r'遠東百貨|遠百|\bfe21\b', {'mall', 'department_store'}),
    ('showtime', r'秀泰', {'mall', 'department_store'}),
    ('uniqlo', r'uniqlo|優衣庫', {'clothes'}),
    ('zara', r'^zara$', {'clothes'}),
    ('net', r'^net$', {'clothes'}),
    ('ikea', r'ikea|宜家', {'furniture', 'interior_decoration', 'houseware'}),
    ('hola', r'\bhola\b|和樂家居', None),
    ('tlw', r'特力屋|b&q', None),
    ('elife', r'全國電子', None),
    ('tk3c', r'燦坤|tk3c', None),
]
RULES = [(i, re.compile(r, re.I), k) for i, r, k in RULES]


def kinds(t):
    return {v for k in ('shop', 'amenity', 'railway') for v in t.get(k, '').split(';') if v}


def classify(t):
    k = kinds(t)
    names = [t[x].strip() for x in ('name', 'brand', 'name:en', 'brand:en', 'name:zh') if t.get(x)]
    if 'station' in k:
        who = ' '.join([t.get('operator', ''), t.get('network', '')] + names)
        if re.search(r'高速鐵路|高鐵|THSR', who, re.I):
            return 'thsr'
        return 'tra' if re.search(r'[臺台]灣鐵路|[臺台]鐵|Taiwan Railway|\bTRA\b', who, re.I) else None
    for i, rx, only in RULES:
        if (only is None or k & only) and any(rx.search(n) for n in names):
            return i
    return 'rest' if 'restaurant' in k else None   # 沒有專屬回饋的餐廳，一律當一般餐廳


def closed(t):
    return any(x.startswith(('disused:', 'abandoned:', 'was:')) and x.split(':')[1] in ('shop', 'amenity') for x in t) \
        or t.get('opening_hours', '').strip().lower() in ('closed', 'off')


def label(t, pid):
    name, br = t.get('name') or t.get('brand') or '', t.get('branch', '').strip()
    if pid in ('thsr', 'tra'):
        name = re.sub(r'^(高鐵|[臺台]鐵)', '', name)
        return ('高鐵' if pid == 'thsr' else '台鐵') + (name if name.endswith('站') else name + '站')
    return (f'{name} {br}' if br and br not in name else name).strip()[:40]


def fetch():
    data = urllib.parse.urlencode({'data': QUERY}).encode()
    for u in SERVERS:
        for n in range(2):
            try:
                print('查詢', u)
                q = urllib.request.Request(u, data, {'User-Agent': 'card-picker-store-list/1.0 (GitHub Pages; manual run)'})
                with urllib.request.urlopen(q, timeout=120) as r:
                    d = json.load(r)
                if d.get('remark') or not d.get('elements'):
                    raise ValueError(d.get('remark') or '沒有資料')
                return d
            except Exception as e:
                print('  失敗：', e)
                if n == 0:
                    time.sleep(15)
    sys.exit('兩個伺服器都查不到，請過一陣子再試。stores.json 沒有更動。')


def main():
    d = json.loads(pathlib.Path(sys.argv[2]).read_text('utf-8')) if len(sys.argv) == 3 and sys.argv[1] == '--from' else fetch()
    ids = {p['id'] for c in json.loads((ROOT / 'cards.json').read_text('utf-8'))['places'] for p in c['p']}
    out, seen = [], {}
    for e in d['elements']:
        t = e.get('tags', {})
        lat, lng = (e.get(k, e.get('center', {}).get(k)) for k in ('lat', 'lon'))
        pid = None if lat is None or closed(t) else classify(t)
        if not pid:
            continue
        assert pid in ids, f'cards.json 沒有這個地點：{pid}'
        lat, lng = round(lat, 5), round(lng, 5)
        key = pid if pid != 'rest' else 'rest' + label(t, pid)
        # 同一家店常同時畫成點和建築，40 公尺內同品牌只留一筆
        if any(abs(a - lat) < .00036 and abs(b - lng) < .0004 for a, b in seen.get(key, [])):
            continue
        seen.setdefault(key, []).append((lat, lng))
        out.append([pid, label(t, pid), lat, lng])
    if len(out) < 100 and '--from' not in sys.argv:
        sys.exit(f'只找到 {len(out)} 家，看起來不完整，stores.json 沒有更動。')
    out.sort()
    n = {}
    for s in out:
        n[s[0]] = n.get(s[0], 0) + 1
    head = {'updated': datetime.date.today().isoformat(), 'area': AREA, 'bbox': BBOX, 'src': 'OpenStreetMap'}
    (ROOT / 'stores.json').write_text(json.dumps(head, ensure_ascii=False)[:-1] + ', "s": [\n' + ',\n'.join(json.dumps(s, ensure_ascii=False) for s in out) + '\n]}\n', 'utf-8')
    print(f'寫好 stores.json，共 {len(out)} 家')
    print('、'.join(f'{k} {v}' for k, v in sorted(n.items(), key=lambda x: -x[1])))


main()
