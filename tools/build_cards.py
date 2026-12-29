import json
CAT=[]
def cat(id,n,items,w=''):
    CAT.append({'id':id,'n':n,'p':[dict(id=a,n=b,**(c[0] if c else {'w':w} if w else {})) for a,b,*c in items]})
L='line jko'
LA='line jko apay'
cat('dept','百貨公司',[('skm','新光三越',{'w':LA+' tspay'}),('sogo','遠東 SOGO'),('feds','遠東百貨'),('bigcity','遠東巨城'),('t101','台北 101'),('breeze','微風'),('hanshin','漢神百貨'),('hanshina','漢神巨蛋'),('uni','統一時代百貨 台北店'),('dream','夢時代'),('eslite','誠品生活'),('lalaport','LaLaport'),('mitsui','三井 OUTLET'),('gloria','華泰名品城'),('global','環球購物中心'),('showtime','秀泰生活'),('nanfang','南紡購物中心'),('chungyo','中友百貨'),('ksogo','廣三 SOGO'),('qsquare','京站'),('miramar','美麗華'),('takashimaya','大葉高島屋'),('honhui','宏匯廣場')],LA)
cat('food','餐廳咖啡',[('rest','一般餐廳'),('wowprime','王品集團'),('mcd','麥當勞'),('sbux','星巴克'),('louisa','路易莎',{'w':LA+' tspay'}),('sushiro','壽司郎')],LA)
cat('deliv','外送',[('ue','Uber Eats'),('fp','foodpanda')])
cat('cvs','超商',[('711','7-ELEVEN',{'w':LA+' tspay icash'}),('fami','全家'),('hilife','萊爾富'),('okm','OKmart')],LA+' tspay')
cat('mart','超市量販',[('px','全聯',{'w':'pxpay'}),('rt','大全聯',{'w':'pxpay'}),('wan','萬家福・樂家康',{'w':LA}),('costco','Costco 賣場',{'only':['fbcostco','fbmomo','fbj']}),('amart','愛買',{'w':LA}),('simple','美廉社',{'w':LA}),('lopia','LOPIA')])
cat('drug','藥妝',[('watsons','屈臣氏'),('cosmed','康是美'),('poya','寶雅')],LA)
cat('web','網購',[('shopee','蝦皮購物'),('momo','momo 購物網',{'w':L}),('pchome','PChome 24h',{'w':L+' pi'}),('coupang','酷澎'),('books','博客來'),('taobao','淘寶'),('costcoweb','Costco 線上購物')])
cat('gas','加油',[('cpc','台灣中油直營站'),('fpcc','台塑系加油站'),('npc','全國加油站'),('costcogas','Costco 加油站')])
cat('move','交通',[('thsr','高鐵'),('tra','台鐵'),('uber','Uber'),('taxi','台灣大車隊')])
cat('fun','影音娛樂',[('vieshow','威秀影城',{'w':LA}),('ambass','國賓影城',{'w':LA}),('skcinema','新光影城',{'w':LA}),('showcinema','秀泰影城',{'w':LA}),('cashbox','錢櫃 KTV',{'w':LA}),('holiday','好樂迪 KTV',{'w':LA}),('netflix','Netflix'),('chatgpt','ChatGPT')])
cat('home','服飾家居 3C',[('uniqlo','UNIQLO'),('zara','ZARA'),('net','NET'),('ikea','IKEA',{'w':LA+' tspay'}),('hola','HOLA'),('tlw','特力屋'),('elife','全國電子',{'w':L+' apay pi'}),('tk3c','燦坤'),('apple','Apple 直營店',{'w':'apay'})],LA)
cat('trip','訂房旅遊',[('agoda','Agoda'),('booking','Booking.com'),('trip','Trip.com'),('klook','Klook'),('kkday','KKday')])
cat('sea','海外實體店',[('jp','日本',{'sea':1}),('kr','韓國',{'sea':1}),('oth','其他國家',{'sea':1})])
CAT.append({'id':'other','n':'其他','p':[{'id':'gen','n':'其他國內一般消費','w':LA}]})
Q={};EXN={}
def q(id,k,t,s): Q[id]={'k':k,'t':t,'s':s}
q('cube2','qual','你用 CUBE App 繳卡費，或設定國泰帳戶自動扣繳嗎？','Level 2：CUBE App 繳卡費或國泰帳戶自動扣繳')
q('cube3','qual','你是國泰世華的財富管理貴賓嗎？','Level 3：國泰財富管理貴賓')
for i,n in [('lx','樂饗購'),('dg','玩數位'),('tr','趣旅行'),('js','集精選'),('fp','台塑家'),('qz','全支付')]: q('cube_'+i,'switch',f'當天會在 CUBE App 切換到「{n}」方案嗎？',f'切換「{n}」方案')
q('uni1','qual','帳單 e 化，而且用玉山台幣帳戶自動扣繳卡費？','帳單 e 化＋玉山帳戶自動扣繳')
q('unipick','switch','你用「任意選」，並把這家選進自選 8 家？','任意選，且這家在自選 8 家內')
q('uniup','qual','這個月有訂閱「UP 選」？（149 點，2027 年起 199 點）','訂閱 UP 選（149 點，2027 起 199 點；或上月刷滿 3 萬＋資產 30 萬免費）')
q('rich2','qual','有設定台新帳戶自動扣繳卡費？（或核卡 60 天內）','Level 2：台新帳戶自動扣繳（新卡 60 天內免設定）')
for i,n in [('day','天天刷'),('big','大筆刷'),('eat','好饗刷'),('net','數趣刷'),('trv','玩旅刷'),('pay','Pay 著刷')]: q('rich_'+i,'switch',f'當天會在 Richart Life App 切換到「{n}」？',f'切換「{n}」')
q('richcp','reg','有領到當月的 LINE Pay 加碼券？','領當月 LINE Pay 加碼券（限量）')
q('hsbcauto','qual','用滙豐帳戶自動扣繳卡費？','滙豐帳戶自動扣繳')
q('dawhot','qual','有設 DAWHO 帳戶自動扣繳，並改用電子或行動帳單？','指定任務：DAWHO 帳戶自動扣繳＋電子或行動帳單')
q('dawho','qual','你是永豐「大戶」等級？（當月做到一項：月均資產 30 萬、單筆換匯滿 5,000 元，或信貸授權扣款）','大戶等級：當月擇一達成，次月生效——月均資產 30 萬、單筆換匯滿 5,000 元、信貸授權扣款')
q('dawhop','qual','你是永豐「大戶 Plus」等級？（月均資產 100 萬，再加單筆換匯滿 5,000 元或台股成交一筆）','大戶 Plus 等級：月均資產 100 萬，再加單筆換匯滿 5,000 元或台股成交一筆')
q('skmmid','qual','你的卡是御璽卡或鈦金卡？','御璽卡或鈦金卡')
q('skminf','qual','你的卡是無限卡或世界卡？','無限卡或世界卡')
q('sogoinf','qual','你的 SOGO 卡是無限卡？','無限卡（上限較高）')
q('feibreg','reg','這個月有登錄成功？（限量）','當月登錄，限量')
q('feibline','qual','有綁定「遠銀 HAPPY+」LINE 個人化服務？','綁定遠銀 HAPPY+ LINE 官方帳號')
q('ctself','qual','會用自助加油機？','限自助加油')
q('ctsea','reg','有登錄海外加碼活動？','登錄海外加碼活動')
q('fbj1','qual','有設富邦帳戶自動扣繳，或電子帳單（要取消紙本）？','富邦帳戶自動扣繳，或電子帳單並取消紙本')
q('fbjreg','reg','這一季有登錄成功？（限量）','每季登錄，限量')
q('ubear','qual','U Bear 卡有設電子帳單（帳單 e 化）？','帳單 e 化')
q('kgireg','reg','這個月有登錄？','每月登錄')
q('kgi3000','spend','這個月行動支付會刷滿 3,000 元？','當月行動支付滿 3,000 元')
q('yuanta','spend','這個月一般消費會滿 20,000 元？','當月一般消費滿 20,000 元')
q('bibei','qual','設台外幣帳戶自動扣繳＋電子帳單，而且月均資產 10 萬元以上（或是大戶）？','台外幣自動扣繳＋電子帳單，月均資產 10 萬或大戶')
for i,k,t,x,n in [
('ileo','qual','有設一銀帳戶自動扣繳和電子帳單？','一銀帳戶自動扣繳＋電子帳單','自扣＋電子帳單'),
('aov','qual','上一期有用星展帳戶自動扣繳成功？','星展帳戶自動扣繳成功','星展自扣'),
('mebill','qual','有設電子帳單，並用兆豐帳戶自動扣繳？','電子帳單＋兆豐帳戶自動扣繳','電子帳單＋自扣'),
('mlito','qual','有設電子帳單，而且當期帳單國內至少刷過 1 筆？','電子帳單，且當期帳單國內消費 1 筆以上','電子帳單'),
('ijoy','spend','i享樂卡當期一般消費會滿 2,999 元？','當期一般消費滿 2,999 元','滿 2,999 元'),
('kana','spend','卡娜赫拉卡當期一般消費會滿 2,999 元？','當期一般消費滿 2,999 元','滿 2,999 元'),
('lohas','qual','有設合庫電子帳單？','電子帳單','電子帳單'),
('mylo','reg','這個月有登錄？（每月 1 日 08:00 開放）','每月登錄，1 日 08:00 開放','登錄'),
('hnweb','qual','有設電子帳單，並綁定華南 LINE 通知？','電子帳單＋綁定華南銀行 LINE 個人化通知','電子帳單＋LINE'),
('sense','spend','當期一般消費會滿 2,000 元？（不含指定通路）','當期一般消費滿 2,000 元（不含指定通路）','滿 2,000 元'),
('bot2','qual','有設電子帳單，並用台銀帳戶自動扣繳？','電子帳單＋台銀帳戶自動扣繳','電子帳單＋自扣'),
('bot','qual','綠行卡有綁定台灣 Pay？','綁定台灣 Pay','綁台灣 Pay'),
('skb','qual','有設電子帳單，並用新光帳戶自動扣繳？','電子帳單＋新光帳戶自動扣繳','兩項任務'),
('ct101d','qual','你的 101 卡是鼎極卡或尊榮鼎極卡？','鼎極卡或尊榮鼎極卡','鼎極'),
('hokii','qual','有台企銀 Hokii 台外幣數位帳戶並扣繳卡費？','Hokii 台外幣數位帳戶並扣繳卡費','Hokii 會員'),
('tbb6','spend','當期帳單會滿 6,000 元？','當期帳單滿 6,000 元','滿 6,000 元'),
('mazu','spend','當期一般消費會滿 3,000 元（不含指定通路），有電子帳單也登錄過？','當期一般消費滿 3,000 元（不含指定通路）＋電子帳單＋登錄一次','滿 3,000 元＋登錄'),
('mazu27','spend','當期一般消費會滿 6,000 元，有電子帳單也登錄過？（2027 年）','當期一般消費滿 6,000 元＋電子帳單＋登錄一次','滿 6,000 元＋登錄'),
('spjcb','qual','有設電子或行動帳單，並用永豐帳戶自動扣繳？','電子或行動帳單＋永豐帳戶自動扣繳','兩項任務'),
('sport','qual','這個月運動有達標？（1 萬大卡或 Apple Watch 指定目標，並設永豐扣繳）','綁定 DACARD App 並達成當月運動目標','運動達標'),
('daway','qual','是 DAWAY GO 等級？（永豐自動扣繳、電子帳單、投資屬性問卷）','DAWAY GO 等級：永豐自動扣繳＋電子帳單＋完成投資屬性問卷','DAWAY GO'),
('ubm','qual','有設聯邦 M 卡電子化帳單？','電子化帳單','電子帳單'),
('yahome','qual','有用遠銀帳戶自動扣繳成功？（不含 Bankee）','遠銀帳戶自動扣繳成功（不含 Bankee）','遠銀自扣'),
('ya3000','spend','樂家+卡當期一般消費會滿 3,000 元？','當期一般消費滿 3,000 元','滿 3,000 元'),
('lxreg','reg','樂行卡當月 27 日前有登錄？','當月 27 日前登錄','登錄'),
('lx3000','spend','樂行卡當期一般消費會滿 3,000 元？','當期一般消費滿 3,000 元','滿 3,000 元'),
('pie','qual','有設帳單 e 化？','帳單 e 化','帳單 e 化'),
('cbfix','switch','2027 上半年有改成「固定回饋」方案？（選了到 6/30 不能再換）','CUBE「固定回饋」方案，選了到 6/30 不能再換','固定回饋'),
('ubauto','qual','U Bear 卡有用玉山台幣帳戶自動扣繳？','玉山台幣帳戶自動扣繳','自動扣繳'),
('mee','qual','有設兆豐電子帳單並取消紙本？','兆豐電子帳單並取消紙本','電子帳單'),
('eslg','qual','是誠品金卡會員？','誠品金卡會員','誠品金卡'),
('eslb','qual','是誠品黑卡會員？','誠品黑卡會員','誠品黑卡'),
('jhreg','reg','吉鶴卡當月有登錄？（每月 15 日 10:00 開放）','每月登錄，15 日 10:00 開放，限 20,000 名','登錄'),
('jh2','spend','吉鶴卡當月國內消費會滿 20,000 元？','當月國內消費滿 20,000 元','滿 2 萬元'),
('feib5','spend','當月在快樂卡指定通路會刷滿 5,000 元？','當月指定通路刷滿 5,000 元','滿 5,000 元'),
('unipx','reg','有在玉山 Wallet 領「週三玉山日」優惠？','玉山 Wallet 領週三優惠（活動期間領一次）','週三領券'),
('mylob','qual','有設彰銀電子帳單，或用彰銀帳戶自動扣繳？','彰銀電子帳單或帳戶自動扣繳','電子帳單或自扣'),
('mebt','qual','有設電子帳單，並用銀行帳戶自動扣繳？（他行帳戶也可以）','電子帳單＋銀行帳戶自動扣繳（他行也可以）','電子帳單＋自扣'),
('spbill','qual','SPORT 卡有設電子帳單或行動帳單？','電子或行動帳單','電子帳單'),
('jhauto','reg','吉鶴卡有用聯邦帳戶自動扣繳，也登錄過？','聯邦帳戶自動扣繳＋登錄一次','自扣＋登錄'),
('kmkr','reg','韓國活動有登錄，而且活動期間累積會滿 6,666 元？','登錄 1 次，且活動期間韓國實體累積滿 6,666 元','登錄＋滿 6,666 元'),
('ld','qual','賴點卡有設電子化帳單，並綁定 LINE Pay？','電子化帳單＋綁定 LINE Pay','電子帳單＋綁 LINE Pay'),
('ubicash','reg','U Bear 卡有登錄 icash Pay 活動？','登錄玉山 icash Pay 活動','登錄'),
('pireg','reg','有登錄 Pi 卡加碼活動？','登錄加碼活動','登錄'),
('pi1','spend','當月一般消費會滿 10,000 元？','當月一般消費滿 10,000 元','月刷滿 1 萬'),
('pi3','spend','當月一般消費會滿 30,000 元？','當月一般消費滿 30,000 元','月刷滿 3 萬'),
('piauto','qual','有用玉山台幣帳戶自動扣繳？','玉山台幣帳戶自動扣繳','自動扣繳'),
('kges','qual','有用凱基帳戶自動扣繳？','凱基帳戶自動扣繳','凱基自扣'),
]:
    q(i,k,t,x);EXN[i]=n
N=dict(cube2='Level 2',cube3='Level 3',uni1='自動扣繳',unipick='任意選',uniup='UP 選',rich2='Level 2',richcp='LINE Pay 券',hsbcauto='自動扣繳',dawho='大戶',dawhop='大戶 Plus',feibreg='登錄',feibline='綁 LINE',unicoup='領券',ctself='自助加油',ctsea='登錄',fbj1='自扣或電子帳單',fbjreg='每季登錄',ubear='電子帳單',kgireg='登錄',kgi3000='滿 3,000 元',yuanta='月刷滿 2 萬',bibei='資產 10 萬＋自扣',skmmid='御璽／鈦金',skminf='無限／世界',sogoinf='無限卡')
N.update(EXN)
for k,v in Q.items(): v['n']=N.get(k, '指定任務' if k=='dawhot' else v['s'].replace('切換',''))
T0=dict(dawho='大大（一般）',cube='沒切換方案',unicard='簡單選',skmcard='白金／金／普卡',dawayc='一般')
C=[]
def card(id,bank,n,unit,u,color,note,rules,af=''):
    C.append(dict(id=id,b=bank,n=n,unit=unit,src=u,col=color,note=note,rules=rules,**({'af':af} if af else {}),**({'t0':T0[id]} if id in T0 else {})))
def R(r,at,sl='a',lab='',q='',pay='card',s='',e='',cap=0,per='月',min=0,n='',ex='',dow=None,even=0,maxtx=0,g=''):
    o=dict(sl=sl,r=r,at=at.split(),pay=pay.split(),lab=lab)
    x=set(ex.split())|({'711','fami','hilife','okm','px','rt'}-set(at.split()) if '*' in at.split() else set())
    if x:o['ex']=sorted(x)
    if q:o['q']=q.split()
    f=lambda d:('2027-' if d[:2]<'09' else '2026-')+d if len(d)==5 else d
    if s:o['s']=f(s)
    if e:o['e']=f(e)
    if cap:o['cap']=cap;o['per']=per
    if min:o['min']=min
    if n:o['n']=n
    if dow:o['dow']=dow
    if even:o['even']=1
    if g:o['g']=g
    if maxtx:o['maxtx']=maxtx
    return o
A='*'  # pay any
H1='2027-06-30'
def cube(p,at,**k):
    nm={'lx':'樂饗購','dg':'玩數位','tr':'趣旅行'}[p]
    return [R(2,at,q='cube_'+p,lab=nm+' Level 1',**k),R(3,at,q=f'cube_{p} cube2',lab=nm+' Level 2',**k),R(3.3,at,q=f'cube_{p} cube3',lab=nm+' Level 3',**k)]
nc='每月可享優惠的消費上限為信用額度＋50 萬，2027/3/1 起改為＋20 萬。'
dep='skm sogo feds bigcity t101 breeze hanshin hanshina uni dream eslite lalaport mitsui gloria global showtime nanfang chungyo ksogo qsquare miramar takashimaya honhui'
card('cube','國泰世華','CUBE 卡','小樹點',[['國泰世華','https://www.cathay-cube.com.tw/cathaybk/personal/product/credit-card/cards/cube-list'],['經理人','https://www.managertoday.com.tw/articles/view/73610'],['寶可孟','https://pokem.tw/cathaybk-cubecard-intro/']],'#cfe9d9',nc+'每天可切換一次方案。2027 上半年新增「固定回饋」方案：國內 1.2%、海外實體 2.5%，選了到 6/30 都不能再換。綁 LINE Pay、街口多半只有 0.3%；Apple Pay、Google Pay 可以。百貨內的 UNIQLO、ZARA、無印等店中店不算。',
 [R(.3,'* sea',pay=A,lab='一般消費'),R(1.2,'*',pay=A,q='cbfix',lab='固定回饋方案',s='01-01',e=H1),R(2.5,'sea',q='cbfix',lab='固定回饋方案',s='01-01',e=H1)]
 +cube('lx',dep+' rest wowprime mcd sbux louisa sushiro ue fp cosmed watsons',e=H1)
 +cube('dg','shopee momo pchome coupang netflix chatgpt',e=H1)+cube('dg','taobao',e='12-31')
 +cube('tr','sea thsr uber taxi agoda trip klook kkday',e=H1,n='台灣大車隊限短程')+cube('tr','booking',e='12-31')
 +[R(2,'711 fami wan px ikea lopia cpc',q='cube_js',lab='集精選',e='12-31'),R(2,'fami lopia cpc',q='cube_js',lab='集精選',s='01-01',e=H1),R(2,'711 fami hilife fpcc',q='cube_fp',lab='台塑家',e=H1),R(2,'px rt',q='cube_qz',pay='pxpay',lab='全支付',e=H1,n='全聯 2027 年起也可用 PXPay')])
ud='skm sogo feds bigcity t101 breeze hanshin uni eslite lalaport mitsui gloria global showtime ue fp momo shopee taobao coupang cosmed wan hola tlw uniqlo net cpc taxi tra thsr uber elife tk3c apple vieshow ambass skcinema cashbox agoda booking trip klook kkday jp kr'
def uni(at,**k):
    k.setdefault('e',H1)
    return [R(2,at,sl='b',lab='百大加碼・簡單選',cap=1000,**k),R(2.5,at,sl='b',lab='百大加碼・任意選',q='unipick',cap=1000,**k),R(3.5,at,sl='b',lab='百大加碼・UP 選',q='uniup',cap=5000,**k)]
card('unicard','玉山','Unicard','e point',[['玉山 Unicard 活動頁','https://event.esunbank.com.tw/credit/unicard/index.html'],['寶可孟','https://pokem.tw/esun-unicardintro/'],['玉山銀行','https://www.esunbank.com/zh-tw/about/faq/content?q=credit_card%2F139'],['Beurlife','https://www.beurlife.com/2024/08/esun-unicard-credit-card.html'],['Money101','https://www.money101.com.tw/blog/%E7%8E%89%E5%B1%B1unicard%E5%85%A8%E8%A7%A3%E6%9E%90']],'#d6ecc9','方案以當月最後一天的設定為準。超商、繳費不算一般消費。UNIQLO、NET 限街邊店；百貨內獨立店不適用。2027 年起移除街口支付、屈臣氏，新增美廉社、秀泰影城、好樂迪。',
 [R(10,'px rt',pay='pxpay',q='unipx',lab='週三玉山日',cap=100,per='週',min=1000,dow=[3],e='12-31',n='單筆滿 1,000 元固定送 100 點'),R(.3,'* sea',pay=A,lab='一般消費',ex='711 fami hilife okm'),R(1,'* sea',pay=A,lab='一般消費',q='uni1',ex='711 fami hilife okm',e=H1)]
 +uni(ud)+uni('watsons',e='12-31')+uni('simple showcinema holiday',s='01-01')
 +uni('*',pay='line',ex='711 fami hilife okm',n='以 LINE Pay 付款算百大指定')+uni('*',pay='jko',ex='711 fami hilife okm',e='12-31',n='以街口支付付款算百大指定'))
def rich(k,n,at,e='2027-12-31'):
    return [R(1.3,at,q='rich_'+k,lab=n+' Level 1',e=e),R(3.3,at,q=f'rich_{k} rich2',lab=n+' Level 2',e=e)]
card('richart','台新','Richart 卡','台新 Point',[['台新 7+1 大刷','https://www.taishinbank.com.tw/TSB/personal/credit/intro/overview/future/ab46dfa7-5d88-11f1-b50f-0050568c09e3'],['貓的碎碎念','https://murmurcats.com/richart-credit-card/'],['台新銀行','https://www.taishinbank.com.tw/TSB/personal/credit/intro/overview/cg047/card001/']],'#ffd9e3','每天 23:59 前可切換一次，當天全部消費照同一方案算。每期可享加碼的消費上限為信用額度＋30 萬。點數每筆最多折抵 30%。超商只有 7-ELEVEN、全家用台新 Pay 才有回饋。國定假日可切「假日刷」，不限通路 2%。2027 年的 LINE Pay 領券加碼還要綁定台新 LINE 官方帳號。另有 Chill 刷（指定火鍋、手搖飲等最高 10%），店家名單請看台新官網。',
 [R(.3,'* sea',pay=A,lab='一般消費')]
 +rich('big','大筆刷','skm sogo feds t101 breeze hanshin lalaport mitsui gloria ikea hola tlw uniqlo zara net')
 +rich('eat','好饗刷','rest wowprime sbux louisa sushiro ue fp cashbox holiday')+rich('net','數趣刷','shopee momo coupang pchome taobao books netflix chatgpt')
 +rich('day','天天刷','wan lopia tra thsr uber taxi cpc watsons cosmed poya')+rich('trv','玩旅刷','sea agoda booking trip klook kkday')
 +[R(1.3,'711 fami',pay='tspay',q='rich_day',lab='天天刷 Level 1',e='2027-12-31'),R(3.3,'711 fami',pay='tspay',q='rich_day rich2',lab='天天刷 Level 2',e='2027-12-31',n='超商單筆最高算到 3,000 元'),R(1.3,'skm louisa ikea 711 fami',pay='tspay',q='rich_pay',lab='Pay 著刷 Level 1',e='2027-12-31'),R(1.3,'*',pay='line',q='rich_pay',lab='Pay 著刷 Level 1',e='2027-12-31'),
   R(3.8,'skm louisa ikea 711 fami',pay='tspay',q='rich_pay rich2',lab='Pay 著刷・台新 Pay',e='2027-12-31',n='超商單筆最高算到 3,000 元'),
   R(2.3,'*',pay='line',q='rich_pay rich2',lab='Pay 著刷・LINE Pay',e='2027-12-31',ex='711 fami hilife okm'),
   R(1.5,'*',sl='b',pay='line',q='richcp',lab='LINE Pay 領券加碼',e='12-31',cap=500,ex='711 fami hilife okm'),R(.7,'*',sl='b',pay='line',q='richcp rich2',lab='LINE Pay 領券加碼',s='01-01',e='03-31',cap=300,ex='711 fami hilife okm')])
lv='skm sogo t101 breeze hanshin mitsui gloria lalaport poya shopee pchome coupang rest wowprime sbux mcd ikea vieshow ambass skcinema showcinema'
card('live','滙豐','Live+ 現金回饋卡','現金積點',[['滙豐卡片頁','https://www.hsbc.com.tw/credit-cards/products/liveplus/'],['滙豐 icash Pay 活動','https://shop.hsbc.com.tw/smartbuy/dept/activity/E002?store_id=P420000&mid=1'],['滙豐銀行','https://www.hsbc.com.tw/content/dam/hsbc/tw/docs/credit-cards/live-plus/cashback-cash-points-method.pdf'],['寶可孟','https://pokem.tw/hsbc-livepluscardintro/'],['Money101','https://www.money101.com.tw/blog/%E4%BF%A1%E7%94%A8%E5%8D%A1%E7%89%B9%E8%BC%AF-%E7%99%BE%E8%B2%A8%E5%85%AC%E5%8F%B8%E8%B6%85%E5%A4%AF%E8%81%AF%E5%90%8D%E5%8D%A1%E6%AF%94%E8%BC%83']],'#d9d3f5','官網已公告延續到 2027/3/31。外送平台沒有加碼。日本、新加坡等 7 國的實體餐廳另加 1%（每期上限 200 點），這裡不計入。指定通路依商店類別碼認定，建議直接刷實體卡；用 LINE Pay、街口可能拿不到加碼。',
 [R(10,'711',sl='i',pay='icash',lab='7-ELEVEN icash Pay 加碼',cap=100,min=150,e='12-31',n='每月有總額限制'),R(.88,'* sea',pay=A,lab='一般消費',e='03-31'),R(3,lv,sl='b',lab='餐飲／購物／娛樂加碼',cap=888,per='期',e='03-31'),R(1,'* sea',sl='c',q='hsbcauto',lab='自動扣繳加碼',cap=200,per='期',e='03-31')])
card('huizuan','滙豐','匯鑽卡','現金積點',[['滙豐 icash Pay 活動','https://shop.hsbc.com.tw/smartbuy/dept/activity/E002?store_id=P420000&mid=1'],['滙豐銀行','https://www.hsbc.com.tw/content/hsbc/tw/zh_tw/credit-cards/products/cashback-titanium/'],['理財學伴','https://moneymate.space/hsbc-cashback-titanium/'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#c9d8f2','累積滿 5,000 點且資產達 30 萬，可把點數翻倍（等於最高 6%，每年限 2 次），這裡不計入。',
 [R(10,'711',sl='i',pay='icash',lab='7-ELEVEN icash Pay 加碼',cap=100,min=150,e='12-31',n='每月有總額限制'),R(1,'* sea',pay=A,lab='一般消費',e=H1),R(3,'momo ue agoda booking netflix',lab='指定通路',cap=2000,per='期',e=H1),R(3,'* 711 fami hilife okm',pay='jko',lab='街口支付',cap=2000,per='期',e=H1)])
card('hsbcvs','滙豐','現金回饋御璽卡','現金積點',[['滙豐 icash Pay 活動','https://shop.hsbc.com.tw/smartbuy/dept/activity/E002?store_id=P420000&mid=1'],['滙豐銀行','https://www.hsbc.com.tw/credit-cards/products/cashback-signature/'],['CreditCards','https://creditcards.com.tw/creditcard/recommended-credit-card/']],'#e3e6ee','免登錄、免切換、無上限。歐盟及英國實體消費沒有回饋。',[R(10,'711',sl='i',pay='icash',lab='7-ELEVEN icash Pay 加碼',cap=100,min=150,e='12-31',n='每月有總額限制'),R(1.22,'*',pay=A,lab='國內消費',e='03-31'),R(2.22,'sea',lab='海外消費',e='03-31')])
card('dawho','永豐','大戶 DAWHO 卡','現金',[['永豐銀行','https://bank.sinopac.com/sinopacBT/personal/credit-card/introduction/bankcard/DAWHO.html'],['大戶官網','https://dawho.tw/about/card/'],['CreditCards','https://creditcards.com.tw/creditcard/sinopac-dawho-credit-card-cashback/']],'#ffe3bf','分大大、大戶、大戶 Plus 三級，不挑通路。國內外加碼共用上限。新加入 DAWHO 網銀的人，到次月底前先享大戶等級。悠遊卡自動加值另有回饋：大戶 3%、大戶 Plus 5%。',
 [R(1,'*',pay=A,lab='國內一般消費',e=H1),R(2,'sea',lab='海外一般消費',e=H1),R(2.5,'* sea',sl='b',pay=A,q='dawhot dawho',lab='大戶加碼',cap=400,per='期',e=H1),R(4,'* sea',sl='b',pay=A,q='dawhot dawhop',lab='大戶 Plus 加碼',cap=1000,per='期',e=H1)])
card('bibei','永豐','幣倍卡','現金',[['永豐銀行','https://bank.sinopac.com/sinopacBT/personal/credit-card/introduction/bankcard/dual-currency-card.html'],['CreditCards','https://creditcards.com.tw/creditcard/recommended-credit-card/']],'#fbe9b7','航空公司、旅行社、Hotels、Expedia、Airbnb、Amazon、日本交通卡儲值也有加碼。用第三方支付不算。',[R(1,'*',pay=A,lab='國內一般消費',e=H1),R(2,'sea',lab='海外一般消費',e=H1),R(4,'sea taobao agoda booking trip klook kkday',sl='b',q='bibei',lab='精選通路加碼',cap=800,per='期',e=H1)])
card('feib','遠東商銀','快樂信用卡','刷卡金',[['遠東商銀 2027 活動','https://www.feib.com.tw/activity?id=1980'],['遠東商銀','https://www.feib.com.tw/upload/creditcard/HappyCardRed/index.html?empbranch=VD2058'],['CreditCards','https://creditcards.com.tw/creditcard/feib-happycard/']],'#ffd0c7','2027 上半年改成：每月登錄（限 15,000 名），當月指定通路滿 5,000 元送 300 元。這裡以 6% 估算，沒滿 5,000 元就沒有。星巴克、路易莎、藥妝 2027 年起不算。2026 年所有 5% 通路合併每月上限 300 元，約刷 6,000 元就到頂。星巴克、路易莎限獨立門市。一般消費另累積 HAPPY GO 點數。',
 [R(5,'sogo feds bigcity amart watsons cosmed poya uniqlo zara net sbux louisa momo shopee coupang',q='feibreg feibline',lab='指定通路',cap=300,e='12-31'),R(5,'*',pay='line',q='feibreg feibline',lab='LINE Pay',cap=300,e='12-31'),R(6,'sogo feds bigcity amart momo shopee coupang zara uniqlo net',q='feibreg feib5',lab='指定通路（當月滿 5,000 元送 300 元）',cap=300,s='01-01',e=H1),R(6,'*',pay='line',q='feibreg feib5',lab='LINE Pay（當月滿 5,000 元送 300 元）',cap=300,s='01-01',e=H1)])
card('jko','台新','街口聯名卡','街口幣',[['台新卡片頁','https://www.taishinbank.com.tw/TSB/personal/credit/intro/overview/future/67e63e69-defd-11f0-b50f-0050568c09e3'],['台新銀行','https://www.taishinbank.com.tw/TSB/personal/credit/intro/overview/cg038/card001/'],['市場先生','https://rich01.com/taishin-jkos-card-review/']],'#f9cfd6','不用登錄、不用切換，實體卡、街口、LINE Pay、Apple Pay 都算。百貨店中櫃和美食街不算。日本限用街口支付的 PayPay 才有加碼，這裡不計入。',
 [R(1,'* sea',pay=A,lab='一般消費',e=H1),R(1,'711 fami hilife okm',pay='jko',lab='超商街口支付',e=H1),R(2.5,'skm feds bigcity lalaport mitsui cosmed simple ue fp kr thsr uber agoda klook kkday vieshow ambass skcinema showcinema cashbox holiday',sl='b',pay=A,lab='精選通路加碼',cap=10000,e=H1)])
card('skmcard','台新','新光三越聯名卡','台新 Point',[['台新銀行','https://www.taishinbank.com.tw/TSB/personal/credit/intro/overview/cg008/card001/'],['Money101','https://www.money101.com.tw/blog/%E4%BF%A1%E7%94%A8%E5%8D%A1%E7%89%B9%E8%BC%AF-%E7%99%BE%E8%B2%A8%E5%85%AC%E5%8F%B8%E8%B6%85%E5%A4%AF%E8%81%AF%E5%90%8D%E5%8D%A1%E6%AF%94%E8%BC%83']],'#f3d3ec','點數回饋不高，主要好處是館內指定品項折扣（最高約 9 折）與停車優惠，館內加碼不含台北車站店和 SKM Park。折扣沒有算進這裡的 %。',
 [R(.3,'* sea',pay=A,lab='一般消費',e='2027-07-31'),R(.6,'skm',sl='b',lab='週五至週日館內加碼',cap=1200,per='期',e='2027-07-31',dow=[5,6,0]),R(.7,'skm',sl='b',q='skmmid',lab='週五至週日館內加碼（御璽／鈦金）',cap=1000,per='期',e='2027-07-31',dow=[5,6,0]),R(.9,'skm',sl='b',q='skminf',lab='週五至週日館內加碼（無限／世界）',cap=10000,per='期',e='2027-07-31',dow=[5,6,0])])
card('rtjcb','台新','大全聯信用卡（JCB）','福利點',[['台新銀行','https://www.taishinbank.com.tw/TSB/personal/credit/intro/overview/future/de8a9d22-8f7f-11f0-b50f-0050568c09e3'],['大全聯','https://www.pxmart.com.tw/mega/campaign/latest-campaign/%E5%A4%A7%E5%85%A8%E8%81%AF%E4%BF%A1%E7%94%A8%E5%8D%A1%20%E9%80%B1%E9%80%B1%E5%85%AD%E6%97%A5%E4%BE%86%E5%A4%A7%E5%85%A8%E8%81%AF'],['貓的碎碎念','https://murmurcats.com/taishin-pxmart-credit-card-guide/']],'#ffd9c9','要先綁定 PX Pay 才拿得到福利點，10 點折 1 元，這裡已換算成元。每滿 100 元才給點。週末用全支付自助結帳滿 2,000 元另送 100 元抵用券，這裡不計入。店內限實體卡、PX Pay、全支付。店外用全支付有 0.8%，自動扣繳 1.5%，這裡不計入。一般全聯門市沒有回饋。',
 [R(.3,'*',pay=A,lab='其他消費',cap=1500,per='期',e='12-31'),R(1.2,'rt',pay='phys pxpay',lab='大全聯店內',e='12-31'),R(1.8,'rt',sl='b',pay='phys pxpay',lab='單筆滿千加碼',cap=100,min=1000,e='12-31'),R(4,'rt',sl='c',pay='pxpay',lab='全支付滿千加碼',cap=300,min=1000,e='12-31')],'2027 年的回饋還沒查到公告')
card('ctsogo','中國信託','遠東 SOGO 聯名卡','SOGO 金',[['中國信託','https://mkt.ctbcbank.com/long/creditcard/CS/index.html'],['Money101','https://www.money101.com.tw/blog/%E4%BF%A1%E7%94%A8%E5%8D%A1%E7%89%B9%E8%BC%AF-%E7%99%BE%E8%B2%A8%E5%85%AC%E5%8F%B8%E8%B6%85%E5%A4%AF%E8%81%AF%E5%90%8D%E5%8D%A1%E6%AF%94%E8%BC%83']],'#cdeee6','2027/1/1 起店內加碼從 2.5% 降為 2%，上限也調降。鼎尊無限卡的上限更高。',[R(.5,'* sea',pay=A,lab='一般回饋',e='2027-12-31'),R(2.5,'sogo',sl='b',pay='card line',lab='店內加碼',cap=2500,e='12-31'),R(2.5,'sogo',sl='b',pay='card line',q='sogoinf',lab='店內加碼（無限卡）',cap=7500,e='12-31'),R(2,'sogo',sl='b',pay='card line',lab='店內加碼',cap=2000,s='01-01',e='2027-12-31'),R(2,'sogo',sl='b',pay='card line',q='sogoinf',lab='店內加碼（無限卡）',cap=6000,s='01-01',e='2027-12-31'),R(2,'sea',lab='海外實體消費',e='2027-12-31')])
card('ct101','中國信託','TAIPEI 101 聯名卡','101 POINT',[['中國信託卡片頁','https://www.ctbcbank.com/twrbo/zh_tw/cc_index/cc_product/cc_introduction_index/C_TAIPEI101.html'],['中國信託','https://www.ctbcbank.com/content/dam/minisite/long/creditcard/NB2019073104-31/index.html'],['Money101','https://www.money101.com.tw/blog/%E4%BF%A1%E7%94%A8%E5%8D%A1%E7%89%B9%E8%BC%AF-%E7%99%BE%E8%B2%A8%E5%85%AC%E5%8F%B8%E8%B6%85%E5%A4%AF%E8%81%AF%E5%90%8D%E5%8D%A1%E6%AF%94%E8%BC%83']],'#cde6f5','館內加碼是 101 POINT，基本回饋是現金。御璽卡海外最高 2.5%、尊榮鼎極卡海外實體最高 3%，條件請看官網，這裡只計基本回饋。另有館內停車優惠。',[R(.5,'*',pay=A,lab='一般消費',e='12-31'),R(1,'*',pay=A,q='ct101d',lab='一般消費（鼎極）',e='12-31'),R(2,'t101',sl='b',lab='館內加碼（101 POINT）',e='12-31'),R(.5,'sea',lab='海外消費',e='12-31'),R(1.2,'sea',q='ct101d',lab='海外消費（鼎極）',e='12-31')],'2027 年的回饋還沒查到公告')
card('uniopen','中國信託','uniopen 聯名卡','OPENPOINT',[['Money101 超商整理','https://www.money101.com.tw/blog/%E4%BF%A1%E7%94%A8%E5%8D%A1%E5%88%B7%E9%80%B2%E8%B6%85%E5%95%86-%E9%80%99%E6%A8%A3%E6%94%AF%E4%BB%98%E5%A5%BD%E5%BA%B7%E5%84%AA%E6%83%A0%E8%B3%BA%E5%BE%88%E5%A4%A7'],['中國信託','https://www.ctbcbank.com/twrbo/zh_tw/cc_index/cc_product/cc_introduction_index/C_uniopen.html'],['台灣信用卡指南','https://twcreditcard.com/card/ctbc-uniopen/'],['Roo.Cash','https://roo.cash/blog/uniopen-card-review/']],'#ffe0c9','指定任務可再加碼，但每月總額有限、常提早額滿，這裡不計入。',
 [R(1,'* 711',pay=A,lab='國內一般消費',e='12-31'),R(2,'711 sbux cosmed books uni wan dream',sl='b',pay='card apay icash',lab='統一集團加碼',cap=500,e='12-31'),R(4,'711',sl='c',pay='icash',lab='icash Pay 加碼',cap=150,min=199,e='12-31',n='每月有總額限制'),R(3,'sea',lab='海外實體消費',e='12-31'),R(8,'sea',sl='b',lab='海外實體加碼',cap=500,e='12-31',n='每月有總額限制')],'2027 年的回饋還沒查到公告')
card('ctline','中國信託','LINE Pay 卡（VISA 御璽）','LINE POINTS',[['中國信託','https://www.ctbcbank.com/content/dam/minisite/long/creditcard/LINEPay/page_travel.html'],['CreditCards','https://creditcards.com.tw/creditcard/ctbcbank-credit-card-recommend/'],['Cardli','https://cardli.app/guides/2026-h2-credit-card-cheatsheet.html']],'#c8efcf','自助加油只限全國加油站的汽油，部分站點不適用。海外加碼是整個活動期間共 450 點，每週二開放 3,000 個名額。',[R(1,'*',pay=A,lab='國內一般消費',e='12-31'),R(4,'npc',sl='c',q='ctself',lab='自助加油加碼',e='12-31',n='限汽油，單筆最多算到 2,250 元'),R(2.8,'sea',lab='海外實體消費',e='12-31'),R(2.2,'sea',sl='b',q='ctsea',lab='海外登錄加碼',cap=450,per='季',s='10-01',e='12-31')],'官網有 2027 年基本回饋計畫，但海外與加油加碼還沒公告')
card('fbmomo','台北富邦','momo 卡','mo 幣／現金',[['台北富邦','https://www.fubon.com/banking/personal/credit_card/all_card/momo/momo.htm']],'#ffd2e8','分期沒有回饋；用 LINE Pay、街口付款只算 1%。上限 2,000 適用到 2027 年 1 月帳單，之後回到 1,000。',[R(1,'* sea',pay=A,lab='一般消費',e='12-31'),R(3,'momo',lab='momo 通路',cap=2000,per='期',e='12-31')],'2027 年的回饋還沒查到公告')
card('fbcostco','台北富邦','Costco 聯名卡','好多金',[['台北富邦','https://www.fubon.com/banking/event/credit_card/costcoweb/index.html']],'#cfdcf5','需有 Costco 會員資格。',[R(1,'* sea',pay=A,lab='店外一般消費',e='2027-12-31'),R(2,'costco costcogas',lab='Costco 店內／加油',e='2027-12-31'),R(3,'costcoweb',lab='Costco 線上購物',e='2027-12-31'),R(1,'costcogas',sl='b',lab='加油加碼',cap=200,per='期',e='2027-12-31')])
card('fbj','台北富邦','J 卡','現金',[['台北富邦','https://www.fubon.com/banking/Personal/credit_card/all_card/omiyage/omiyage.htm'],['Cardli','https://cardli.app/guides/2026-h2-credit-card-cheatsheet.html'],['Roo.Cash','https://roo.cash/blog/fubon-credit-card-recommendation/']],'#dfe9c4','日韓泰專用。加碼需單筆滿 1,000 元。',[R(.5,'* oth',pay=A,lab='一般消費',e='12-31'),R(1,'* oth',pay=A,q='fbj1',lab='一般消費',e='12-31'),R(.5,'jp kr',lab='日韓消費',e='12-31'),R(3,'jp kr',q='fbj1',lab='日韓消費',e='12-31'),R(3,'jp kr',sl='b',q='fbjreg',lab='日韓登錄加碼',cap=1000,per='季',min=1000,e='12-31')],'2027 年的回饋還沒查到公告')
card('ubear','玉山','U Bear 卡','現金',[['玉山 U Bear 活動頁','https://event.esunbank.com.tw/credit/ubear/index.html'],['Money101 超商整理','https://www.money101.com.tw/blog/%E4%BF%A1%E7%94%A8%E5%8D%A1%E5%88%B7%E9%80%B2%E8%B6%85%E5%95%86-%E9%80%99%E6%A8%A3%E6%94%AF%E4%BB%98%E5%A5%BD%E5%BA%B7%E5%84%AA%E6%83%A0%E8%B3%BA%E5%BE%88%E5%A4%A7'],['玉山銀行','https://www.esunbank.com/zh-tw/about/faq/content?q=credit_card%2F141'],['CreditCards','https://creditcards.com.tw/creditcard/recommended-credit-card/']],'#d3f0ea','一般消費要電子帳單和自動扣繳都做才有 1%，只做一項是 0.5%。高鐵、台鐵限線上購票。icash Pay 加碼每月 15 日 10:00 開放登錄，限 6,000 名。影音 AI 訂閱需直接在平台刷卡。',
 [R(6,'711',sl='c',pay='icash',q='ubicash',lab='icash Pay 登錄加碼',cap=200,e='12-31'),R(.5,'* sea',pay=A,q='ubear',lab='一般消費',e='02-28'),R(1,'* sea',pay=A,q='ubear ubauto',lab='一般消費',e='02-28'),R(2,'shopee momo pchome coupang books taobao ue fp thsr tra agoda booking klook kkday',sl='b',q='ubear',lab='網購加碼',cap=150,per='期',e='02-28'),R(2,'*',sl='b',pay='line jko',q='ubear',lab='第三方行動支付加碼',cap=150,per='期',e='02-28'),R(10,'netflix chatgpt',lab='影音與 AI 訂閱',cap=100,per='期',e='02-28')])
card('kumamon','玉山','熊本熊卡','現金',[['玉山熊本熊卡','https://www.esunbank.com/zh-tw/personal/credit-card/intro/bank-card/kumamon_card'],['玉山銀行','https://www.esunbank.com/zh-tw/personal/credit-card/discount/shopInfo?sno=8039'],['CreditCards','https://creditcards.com.tw/creditcard/recommended-credit-card/']],'#e8dccb','日本指定商店登錄後另加 6%。2027/1/1～3/31 擴大到台灣（限街口支付）和韓國的指定商店，每期合計上限 400 元。店家名單請看玉山官網，這裡不計入。',[R(2.5,'jp',lab='日本一般消費',e=H1),R(.5,'*',pay=A,q='uni1',lab='國內一般消費',e=H1),R(2.5,'kr',q='kmkr',lab='韓國實體消費',s='01-01',e='03-31')])
card('sunnyjcb','陽信','JCB 晶緻卡','紅利點數',[['陽信銀行','https://www.sunnybank.com.tw/net/Page/Tmenu/500'],['CreditCards','https://creditcards.com.tw/creditcard/recommended-credit-card/']],'#dceef0','行動支付和外送的加碼合計每月上限 300 點。國內要綁 LINE Pay、街口、台灣 Pay 或悠遊付才有加碼。',[R(1,'* oth',pay=A,lab='一般消費',e='12-31'),R(4,'*',sl='b',pay='line jko',lab='行動支付加碼',cap=300,e='12-31'),R(4,'ue fp',sl='b',lab='外送平台加碼',cap=300,e='12-31'),R(3,'jp kr',lab='日韓泰消費',e='12-31')],'2027 年的回饋還沒查到公告')
card('sunnyvisa','陽信','VISA 曜晶卡','曜晶紅利',[['陽信銀行','https://www.sunnybank.com.tw/net/Page/Tmenu/503'],['CreditCards','https://creditcards.com.tw/creditcard/recommended-credit-card/']],'#efe3f6','紅利效期 6 個月。',[R(.6,'*',pay=A,lab='國內一般消費',e='12-31'),R(3.1,'sea',lab='海外消費',e='12-31')],'2027 年的回饋還沒查到公告')
card('kgi','凱基','魔 BUY 卡','現金積點',[['凱基銀行','https://www.kgibank.com.tw/zh-tw/personal/credit-card/list/more-buy-credit-card'],['CreditCards','https://creditcards.com.tw/creditcard/line-pay-line-point-credit-card/']],'#f6dcc6','悠遊付、全支付、icash Pay 等 12 種行動支付都算。每月刷 3,000～9,090 元之間最划算。',[R(.7,'*',pay=A,lab='一般消費',e='12-31'),R(2,'sea',lab='海外消費',e='12-31'),R(3.3,'*',sl='b',pay='line jko apay pi',q='kgireg kgi3000',lab='行動支付加碼',cap=300,e='12-31')],'2027 年的期限還沒查到明確公告')
card('panda','樂天','Panda J 卡','刷卡金',[['樂天信用卡','https://www.card.rakuten.com.tw/corp/ads/04-sp.xhtml'],['Money101','https://www.money101.com.tw/blog/%E4%BF%A1%E7%94%A8%E5%8D%A1%E5%88%B7%E9%80%B2%E8%B6%85%E5%95%86-%E9%80%99%E6%A8%A3%E6%94%AF%E4%BB%98%E5%A5%BD%E5%BA%B7%E5%84%AA%E6%83%A0%E8%B3%BA%E5%BE%88%E5%A4%A7'],['CreditCards','https://creditcards.com.tw/creditcard/line-pay-line-point-credit-card/']],'#d2d9e8','超商、全聯沒有回饋。國內加碼合計每期上限 250 元，航空公司與 12 家旅行社也算。日韓泰要用當地幣別結帳。',
 [R(.5,'*',pay=A,lab='國內一般消費',e='12-31'),R(2.5,'*',sl='b',pay='line jko',lab='LINE Pay／街口加碼',cap=250,per='期',e='12-31'),R(2.5,'cpc fpcc npc',sl='b',lab='加油加碼',cap=250,per='期',e='12-31'),R(1.5,'sea',lab='海外一般消費',e='12-31'),R(2.5,'jp kr',sl='b',g='s',lab='日韓泰實體加碼',cap=300,per='期',e='12-31')],'2027 年的回饋還沒查到公告')
card('laidian','聯邦','賴點卡','LINE POINTS',[['聯邦銀行','https://activity.ubot.com.tw/2026LaiDianCard/index.htm'],['Cardli','https://cardli.app/guides/2026-h2-credit-card-cheatsheet.html']],'#c9f0d8','所有回饋都要先設電子化帳單並綁定 LINE Pay。偶數日加碼每月有總額，曾在 12 日就額滿。萊爾富另有折扣，請看官網。',
 [R(1,'*',pay=A,q='ld',lab='國內一般消費',e='12-31'),R(1,'*',sl='c',pay='line',q='ld',lab='LINE Pay 加碼',cap=200,min=100,e='12-31'),R(5,'wowprime sbux louisa sushiro mcd watsons poya hola ikea',sl='b',pay='line',q='ld',lab='偶數日指定餐飲加碼',cap=150,min=100,e='12-31',even=1),R(3,'sea',q='ld',lab='海外消費',e='12-31')],'2027 年的回饋還沒查到公告')
card('yuanta','元大','世界卡','現金',[['元大銀行','https://www.yuantabank.com.tw/bank/creditCard/creditCard/in.do?id=2c1196cb44000001a6c8'],['Cardli','https://cardli.app/guides/2026-h2-credit-card-cheatsheet.html']],'#f5e6a8','依結帳日不同，活動在 2027/1/1～1/26 之間結束，這裡取最早的一天。飯店住宿 5%。加油、電信、飯店合併計算上限。',[R(.3,'*',pay=A,lab='一般消費',cap=500,per='期',e='2027-01-01'),R(10,'cpc fpcc',q='yuanta',lab='加油',cap=500,per='期',e='2027-01-01')],'2027 年的回饋還沒查到公告')

NC='711 fami hilife okm px'
card('ileo','第一','iLEO 信用卡','現金',[['第一銀行 2027 活動','https://card.firstbank.com.tw/sites/card/zh_TW/1565690699488'],['第一銀行','https://card.firstbank.com.tw/sites/card/zh_TW/1565697445348'],['Money101','https://www.money101.com.tw/blog/ileo%E4%BF%A1%E7%94%A8%E5%8D%A1'],['理享人生','https://lixianglife.net/creditcard/37691/']],'#cfe0fb','官網寫指定通路 2% 要綁指定行動支付；直接刷卡算不算，還沒確認，這裡先不計入。電信、旅行社、航空也算。單筆滿千加碼只到 2026/12/31。海外實體店另有 1% 加碼，這裡不計入。新戶另有限時加碼，這裡不計入。',
 [R(.5,'*',pay=A,lab='一般消費',e=H1),R(.5,'sea',lab='海外一般消費',e=H1),R(1.5,'*',sl='b',pay='line jko',lab='LINE Pay／街口加碼',cap=500,per='期',e=H1),R(1.5,'momo shopee pchome books eslite watsons cosmed poya netflix chatgpt apple fp ue kkday klook',sl='b',pay='apay',lab='指定通路加碼',cap=500,per='期',e=H1),R(1.5,'sea',sl='b',lab='外幣消費加碼',cap=500,per='期',e=H1),R(1,'*',sl='c',pay='line jko apay',q='ileo',lab='單筆滿千加碼',cap=200,per='期',min=1000,e='12-31')])
card('aovc','星展','傳說對決聯名卡','現金積點',[['星展銀行','https://www.dbs.com.tw/personal-zh/cards/dbs-aov/index.html'],['寶可孟','https://pokem.tw/dbs-aovcard-intro/']],'#e4d0f7','指定通路超過 40 個，另有遊戲儲值、售票、速食等，名單請看官網。麥當勞等小額支付店家只有加碼 9%，沒有基本回饋。LINE Pay 從 2026 下半年起不再加碼。',
 [R(.2,'*',pay=A,lab='國內一般消費',ex='mcd',e=H1),R(1,'*',pay=A,q='aov',lab='國內一般消費',ex='mcd',e=H1),R(9,'shopee taobao ue fp mcd netflix',sl='b',q='aov',lab='精選通路加碼',cap=500,e=H1),R(1,'sea',lab='海外一般消費',e=H1),R(4,'jp kr',sl='b',q='aov',lab='指定國家實體店加碼',cap=500,e=H1)])
card('everyday','星展','everyday 威士御璽卡','活利積分',[['星展銀行','https://www.dbs.com.tw/personal-zh/cards/everyday/index.html'],['寶可孟','https://pokem.tw/dbs-2026-cards-guide/']],'#ffd0c9','每 25 元積 1 點，這裡以 1,000 點折 40 元換算成 %。Netflix、Disney+、YouTube、Spotify、iTunes 是 10 倍積分。換刷卡金最少要 5,000 點。主要好處是停車：當月有刷，次月可用積分折抵台灣聯通停車；當月滿 2 萬元，次月每天 2 小時。舊的 everyday 鈦金卡已停發，一般消費積分相同，官網沒有列出影音 10 倍。',
 [R(.16,'* sea',pay=A,lab='一般消費',e='12-31'),R(1.6,'netflix',lab='影音串流 10 倍積分',e='12-31')],'2027 年的回饋還沒查到公告')
card('eco','星展','eco 永續卡','現金積點',[['星展銀行','https://www.dbs.com.tw/personal-zh/cards/dbs_eco/index.html'],['市場先生','https://rich01.com/dbs-eco-card-review/']],'#cdeccf','Tesla 充電、Gogoro 電池資費等指定通路最高 10%。其他國家裡，泰國、新加坡、美洲、歐洲實體店也有 5%。',
 [R(1,'711 fami hilife okm',pay='jko',lab='超商街口支付',e='12-31'),R(1,'* sea',pay=A,lab='一般消費',e='12-31'),R(4,'jp kr',sl='b',lab='指定國家實體店加碼',cap=600,per='期',e='12-31')],'2027 年的回饋還沒查到公告')
card('emiao','兆豐','e秒刷鈦金卡','現金',[['兆豐銀行','https://www.megabank.com.tw/personal/credit-card/card/overview/young2'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html'],['懶人理財','https://lazymoney.tw/credit-cards/bank/mega']],'#d5dcf6','國內外網購都算，包含影音、AI 服務和叫車 App；LINE Pay、街口等第三方支付不算。0.5% 加碼沒有上限，但要電子帳單（不含行動帳單）且上一期自動扣繳成功。期限到 2026 年 12 月帳單結帳日。新戶另有加碼，這裡不計入。',
 [R(.5,'*',pay=A,lab='一般消費',e='12-31'),R(2.5,'shopee momo pchome coupang books taobao netflix chatgpt uber',lab='網購',cap=200,per='期',e='12-31'),R(.5,'shopee momo pchome coupang books taobao netflix chatgpt uber',sl='b',q='mebill',lab='網購加碼',e='12-31')],'2027 年的回饋還沒查到公告')
card('bt21','兆豐','宇宙明星 BT21 卡','現金',[['兆豐銀行','https://www.megabank.com.tw/personal/credit-card/card/overview/bt21creditcard'],['CreditCards','https://creditcards.com.tw/creditcard/mobile-payment-credit-card/']],'#fbd3ea','行動支付包含 Apple Pay、Google Pay、LINE Pay、街口、台灣 Pay。海外用這些行動支付也有加碼，最高 4%，這裡不計入。',
 [R(.3,'*',pay=A,lab='國內一般消費',e='12-31'),R(1,'*',pay=A,q='mee',lab='國內一般消費',e='12-31'),R(1.3,'sea',lab='海外一般消費',e='12-31'),R(2,'sea',q='mee',lab='海外一般消費',e='12-31'),R(2,'*',sl='b',pay='line jko apay',q='mee mebt',lab='行動支付加碼',cap=200,per='期',e='12-31')],'2027 年的回饋還沒查到公告')
card('lito','兆豐','利多御璽卡','現金',[['兆豐銀行','https://www.megabank.com.tw/personal/credit-card/card/overview/cash-rebate-biz'],['CreditCards','https://creditcards.com.tw/creditcard/megabank-credit-card-recommended/']],'#f7e2b0','網購 1% 不含第三方支付。海外登錄並自動扣繳另加 0.1%。每月登錄且指定行動支付滿 5,000 元，另送 300 元全家即享券，這裡不計入。',
 [R(.6,'*',pay=A,lab='國內一般消費',e='12-31'),R(1,'shopee momo pchome coupang books taobao',lab='網購',e='12-31'),R(2,'sea',lab='海外消費',e='12-31'),R(3,'sea',q='mlito',lab='海外消費',e='12-31')],'2027 年的回饋還沒查到公告')
card('ijoyc','合作金庫','i享樂生活卡','現金',[['合作金庫活動頁','https://portal.tcb-bank.com.tw:8443/Campaign/I_Joy_2023/index.html'],['合作金庫','https://www.tcb-bank.com.tw/personal-banking/credit-card/intro/overview'],['CreditCards','https://creditcards.com.tw/creditcard/mobile-payment-credit-card/']],'#cfeef0','加油只限中油直營站；外送叫車只限 Uber、Uber Eats、foodpanda。每一類通路各自計算上限。',
 [R(1,'*',pay=A,lab='國內一般消費',e='12-31'),R(2,'sea',lab='海外消費',e='12-31'),R(4,'*',sl='b',pay='line jko pi',q='ijoy',lab='行動支付加碼',cap=100,e='12-31'),R(4,'cpc ue fp uber',sl='b',q='ijoy',g='m',lab='加油／外送叫車加碼',cap=100,e='12-31')],'2027 年的回饋還沒查到公告')
card('kanag','合作金庫','卡娜赫拉悠遊聯名卡','現金',[['寶可孟 超商整理','https://pokem.tw/fourconveniencestore-cashback/'],['合作金庫','https://www.tcb-bank.com.tw/personal-banking/credit-card/intro/overview/kanahei'],['CreditCards','https://creditcards.com.tw/creditcard/mobile-payment-credit-card/']],'#d2f3dc','行動支付限綁卡掃碼付款，感應不算；悠遊付、icash Pay、台灣 Pay 也有。Spotify、YouTube Premium、Disney+ 與 Gogoro 等綠能通路也有 10%。加碼每類 100 元、合計 300 元，每類約刷 1,000 元就到頂。',
 [R(1,'fami',pay='jko',lab='一般消費',e='12-31'),R(10,'fami',sl='b',pay='jko',q='kana',lab='行動支付加碼',cap=100,e='12-31'),R(1,'* sea',pay=A,lab='一般消費',e='12-31'),R(10,'netflix',sl='b',q='kana',g='v',lab='影音遊戲加碼',cap=100,e='12-31'),R(10,'*',sl='b',pay='line jko',q='kana',lab='行動支付加碼',cap=100,e='12-31')],'2027 年的回饋還沒查到公告')
card('kanab','合作金庫','卡娜赫拉 icash 聯名卡','現金',[['合作金庫','https://www.tcb-bank.com.tw/personal-banking/credit-card/intro/overview/icash-kanahei']],'#c9e2fb','夢想鑽現卡（夢想藍）。',
 [R(1,'* sea',pay=A,lab='一般消費',e='12-31'),R(2,'shopee momo pchome coupang books',sl='b',lab='網購加碼',cap=150,per='期',e='12-31')],'2027 年的回饋還沒查到公告')
card('lohasc','合作金庫','樂活卡','現金',[['合作金庫','https://portal.tcb-bank.com.tw:8443/Campaign/Lohas2023/index.html'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#e0e8c4','悠遊卡自動加值也有加碼。安養機構與台灣 Pay 另有加碼，單筆最高 9%，這裡不計入。',[R(.5,'*',pay=A,lab='國內一般消費',e='12-31'),R(1,'*',pay=A,q='lohas',lab='國內一般消費',e='12-31'),R(1.5,'sea',lab='海外消費',e='12-31'),R(5,'thsr tra',sl='b',q='lohas',lab='大眾運輸加碼',cap=100,e='12-31')],'2027 年的回饋還沒查到公告')
card('mylocard','彰化','My樂現金回饋卡','現金',[['彰化銀行 My樂卡','https://mylove.bankchb.com/'],['彰化銀行','https://www.bankchb.com/frontend/mashup.jsp?funcId=cdf27f7215'],['CreditCards','https://creditcards.com.tw/creditcard/mobile-payment-credit-card/']],'#fbd9c4','行動支付也包含 Google Pay、台灣 Pay、悠遊付。指定通路再加 1%：數位帳戶月均 2 萬元加 0.5%，用台灣 Pay 或 Google Pay 加 0.5%，這裡不計入。百貨限官網列出的 25 家。',
 [R(.5,'*',pay=A,lab='國內一般消費',e='12-31'),R(1,'sea',lab='海外一般消費',e='12-31'),R(3,'*',sl='b',pay='line jko pi',q='mylo',lab='行動支付加碼',cap=200,e='12-31'),R(1.5,'simple wan amart rest wowprime sbux mcd skm sogo feds eslite t101 breeze qsquare chungyo hanshin nanfang miramar takashimaya',sl='c',pay=A,q='mylob',lab='指定通路加碼',cap=500,e='12-31'),R(1.5,'sea',sl='c',q='mylob',lab='海外加碼',e='12-31')],'2027 年的回饋還沒查到公告')
card('mygo','彰化','My購卡','現金',[['懶人理財','https://lazymoney.tw/credit-cards/card/chb-my-go'],['彰化銀行','https://mylove.bankchb.com/MyGo_online_shopping/index.html'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#ffd4d9','所有加碼合併每月上限 300 元。指定遊戲平台、Amazon 等海外電商也有 6%。淘寶是否還在 6% 名單，各來源說法不同，這裡以 2% 計。',
 [R(1,'* sea',pay=A,lab='一般消費',e='12-31'),R(1,'shopee momo pchome coupang books taobao',sl='b',lab='網購加碼',cap=300,e='12-31'),R(3,'momo shopee pchome',sl='b',lab='週六日國內電商加碼',cap=300,e='12-31',dow=[6,0]),R(5,'netflix',sl='b',lab='指定影音加碼',cap=300,e='12-31'),R(5,'agoda klook trip',sl='b',lab='指定旅遊平台加碼',cap=300,e='12-31',n='限線上預付的訂房')],'2027 年的回饋還沒查到公告')
card('hnwebc','華南','i網購生活卡','現金',[['華南銀行','https://www.hncb.com.tw/wps/portal/HNCB/card/introduce/cash_feedback_card/card_i_shopping'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#ffdfc2','一般消費是紅利點數，這裡不計入。',[R(2,'shopee momo pchome coupang books',q='hnweb',lab='網購',cap=200,per='期',min=300,e='12-31')],'2027 年的回饋還沒查到公告')
card('minion','上海商銀','小小兵回饋卡','現金',[['上海商銀','https://www.scsb.com.tw/content/card/card18.html'],['Roo.Cash','https://roo.cash/creditcard/info/%E4%B8%8A%E6%B5%B7%E5%95%86%E9%8A%80%E5%B0%8F%E5%B0%8F%E5%85%B5%E5%9B%9E%E9%A5%8B%E5%8D%A1-scsb-minion-cash']],'#fff0a6','用上海商銀帳戶扣繳，六大指定影城最高 12%（每期上限 200 元），影城名單請看官網。每筆無條件捨去到元。',
 [R(1.234,'*',pay=A,lab='國內消費',cap=1000,per='期',e='12-31'),R(2.234,'sea',lab='海外消費',cap=1000,per='期',e='12-31')],'2027 年的回饋還沒查到公告')
card('teresa','上海商銀','Teresa 卡','現金',[['上海商銀','https://www.scsb.com.tw/content/card/card03_g1.html'],['上海商銀 2027 公告','https://www.scsb.com.tw/content/detailPage/6127'],['符碼記憶','https://www.fuma.me/2022/10/scsb-teresa.html'],['上海商銀','https://www.scsb.com.tw/content/card/card18.html']],'#fbd0e0','官網已公告 2027 年續行，但還沒查到結束日期。2027 年起 3.8% 排除 mo 店+、Yahoo 拍賣、EZTABLE、inline。餐廳限獨立門市。',
 [R(.8,'* kr oth',pay=A,lab='一般消費'),R(3.8,'rest wowprime ue fp momo shopee pchome coupang',lab='指定通路',cap=380,per='期'),R(2,'jp',lab='日幣消費',cap=1000,per='期')])
card('sensec','台中銀','My Sense 御璽卡','現金',[['台中銀行','https://www.tcbbank.com.tw/creditcard/J_Credit_MySense_01.html'],['CreditCards','https://creditcards.com.tw/creditcard/mobile-payment-credit-card/']],'#d8e4c8','愛奇藝、KKBOX、Spotify、Disney+ 也有 10%，全部共用每月 300 元上限。沒達門檻或其他國內消費的回饋請看官網。',[R(10,'*',pay='line jko',q='sense',lab='LINE Pay／街口',cap=300,e='2028-01-05'),R(10,'thsr ue fp netflix',q='sense',lab='指定通路',cap=300,e='2028-01-05'),R(1.5,'sea',lab='海外消費',e='2027-12-31')])
card('skhuan','新光','寰宇現金回饋卡','點數',[['新光銀行','https://www.skbank.com.tw/promotions/Credit/300321'],['台新合併專區','https://mkp.taishinbank.com.tw/TsCms/marketing/expose/WM_20260916154436415/index.html'],['CreditCards','https://creditcards.com.tw/creditcard/mobile-payment-credit-card/']],'#e7d6f3','2026/10/30 已停止申辦。加碼到 12 月當期帳單為止，最晚 12/27。',[R(.6,'*',pay=A,lab='國內一般消費',e='12-31'),R(1.5,'sea',lab='海外一般消費',e='12-31'),R(.4,'*',sl='b',pay=A,q='skb',lab='任務加碼',cap=1000,per='期',e='12-27'),R(1.5,'sea',sl='b',q='skb',lab='任務加碼',cap=1000,per='期',e='12-27'),R(2,'*',sl='c',pay='line jko apay pi',q='skb',lab='行動支付加碼',cap=200,per='期',e='12-27'),R(2,'shopee books',sl='c',q='skb',lab='指定網購加碼',cap=200,per='期',e='12-27')],'2027/1/1 起改用台新 Richart 卡的權益，3～6 月換發新卡')
card('botgreen','臺灣銀行','綠行卡','刷卡金',[['臺灣銀行','https://wwwap.bot.com.tw/greengocard/'],['CreditCards','https://creditcards.com.tw/creditcard/2026-recommended-credit-card/'],['CreditCards 行動支付','https://creditcards.com.tw/creditcard/mobile-payment-credit-card/']],'#cbead6','指定餐廳、服飾、家居、旅宿也有最高 6%，名單請看官網。所有加碼合計每月帳單上限 300 元，新戶 500 元。',
 [R(.5,'*',pay=A,lab='國內一般消費',e='12-31'),R(1,'*',pay=A,q='bot2',lab='國內一般消費',e='12-31'),R(2.2,'sea',lab='海外一般消費',e='12-31'),R(1,'*',sl='b',pay='line jko apay',q='bot2 bot',lab='行動支付加碼',cap=300,e='12-31'),R(5,'thsr tra uber',sl='b',q='bot2 bot',lab='低碳出行加碼',cap=300,e='12-31')],'2027 年的回饋還沒查到公告')
card('tbbgreen','臺灣企銀','永續生活卡','現金',[['臺灣企銀','https://www.tbb.com.tw/web/guest/-34'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#cdf0df','基本回饋頁面沒寫 2027 年的期限，但 Hokii 加碼寫到 2027/12/31。只有部分帳戶的 Hokii 會員，加碼是 0.3% 或 0.6%。登錄後指定綠色交通最高 10%（每月上限 300 元），這裡不計入。',
 [R(.5,'*',pay=A,lab='國內一般消費',e='2027-12-31'),R(1.5,'sea',lab='海外一般消費',e='2027-12-31'),R(1,'* sea',sl='b',pay=A,q='hokii tbb6',lab='Hokii 會員加碼',cap=350,per='期',e='2027-12-31')])
card('tbbmazu','臺灣企銀','朝天宮認同卡','現金',[['臺灣企銀卡片頁','https://www.tbb.com.tw/zh-tw/personal/cards/products/overview/chaotiangong-creditcard'],['臺灣企銀','https://www.tbb.com.tw/web/guest/-288'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#ffd6b8','台鐵限官網、官方 App 或臨櫃購票。和運、格上租車也有加碼。藥妝加碼只到 2026 年底。2027 年的加碼從 2 月帳單起算，用 LINE Pay、街口等第三方支付可能沒有加碼。',[R(.3,'*',pay=A,lab='國內消費'),R(1.5,'sea',lab='海外消費'),R(4.7,'rest wowprime ue fp tra watsons cosmed poya uber taxi',sl='b',q='mazu',lab='指定通路加碼',cap=500,per='期',e='12-31'),R(2.7,'rest wowprime ue fp tra uber taxi shopee momo pchome coupang',sl='b',q='mazu27',lab='指定通路加碼',cap=500,per='期',s='01-01',e='2027-12-31')])
card('spjcbc','永豐','現金回饋 JCB 卡','現金',[['永豐卡片頁','https://bank.sinopac.com/sinopacbt/personal/credit-card/introduction/bankcard/cashcardJCB.html'],['寶可孟','https://pokem.tw/sinopac-cashback-jcb-intro/'],['永豐銀行','https://bank.sinopac.com/sinopacBT/webevents/2010_JCARD/index.html']],'#ffd9d0','日韓泰實體每季滿 2 萬並登錄，另有 5%（每季上限 1,000 元，活動 2027/1/1～6/30），這裡不計入。',
 [R(1,'*',pay=A,lab='國內一般消費',e=H1),R(2,'sea',lab='海外一般消費',e=H1),R(3,'hanshin hanshina sogo feds momo shopee pchome taobao coupang jp',sl='b',q='spjcb',lab='特選通路加碼',cap=300,per='期',e=H1),R(3,'*',sl='b',pay='pxpay',q='spjcb',lab='全支付加碼',ex=NC,cap=300,per='期',e=H1)])
card('sportc','永豐','SPORT 卡','豐點',[['永豐銀行','https://bank.sinopac.com/sinopacBT/personal/credit-card/introduction/bankcard/sportcard.html'],['Beurlife','https://www.beurlife.com/2020/09/sinobank-sport-credit-card.html'],['CreditCards','https://creditcards.com.tw/creditcard/sinopac-sport-credit-card/']],'#d0f0ff','要下載大咖 DACARD App 並有運動數據，否則完全沒有回饋。2027/1/1 起不再受理新申請，舊卡友權益到 6/30。指定運動健身、電競通路也有加碼。',
 [R(.3,'* sea',pay=A,lab='一般消費',e=H1),R(1,'* sea',pay=A,q='spbill',lab='一般消費',e=H1),R(1,'* sea',sl='b',pay=A,q='sport',lab='運動達標加碼',cap=50,e=H1),R(3,'* sea',sl='c',pay='apay',q='sport',lab='Apple Pay／Google Pay 加碼',cap=300,e=H1),R(3,'watsons cosmed poya',sl='c',q='sport',lab='指定藥妝加碼',cap=300,e=H1)])
card('dawayc','永豐','DAWAY 卡','LINE POINTS',[['永豐卡片頁','https://bank.sinopac.com/sinopacbt/personal/credit-card/introduction/bankcard/DAWAY.html'],['永豐銀行','https://bank.sinopac.com/sinopacBT/webevents/2024_DAWAY/index.html'],['CreditCards','https://creditcards.com.tw/creditcard/sinopac-credit-card-digital-account-recommend/'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#cdf5d3','要先綁定 LINE Pay 才拿得到點數。海外用 LINE Pay 也有加碼。新戶另加 6%（每期上限 500 點），這裡以既有卡友計。',
 [R(.5,'*',pay=A,lab='國內一般消費',e=H1),R(2.5,'sea',lab='海外一般消費',e=H1),R(1.5,'*',sl='b',pay='line',q='daway',lab='LINE Pay 加碼（既有卡友）',cap=300,per='期',e=H1)])
card('ublb','聯邦','LINE Bank 聯名卡','刷卡金',[['聯邦銀行','https://activity.ubot.com.tw/LINEBankCard/index.htm'],['貓的碎碎念','https://murmurcats.com/ubot-line-bank-credit-card/'],['寶可孟','https://pokem.tw/linebank-ubot-creditcard-intro/']],'#c7f0c9','要先有 LINE Bank 帳戶。超商、全聯沒有回饋。遊戲、購票通路也有加碼。',
 [R(1,'*',pay=A,lab='國內一般消費',ex=NC,e='2027-07-31'),R(2.5,'sea',lab='海外一般消費',e='2027-07-31'),R(3,'momo pchome taobao shopee coupang netflix',sl='b',lab='指定網購／影音加碼',cap=300,e='2027-07-31')])
card('ubmc','聯邦','幸福 M 卡','現金',[['聯邦銀行','https://activity.ubot.com.tw/2026Mcard/index.htm'],['寶可孟','https://pokem.tw/ubot-2026h2-cards/'],['CreditCards','https://creditcards.com.tw/creditcard/ubot-credit-card-recommended/']],'#ffd0d4','6% 每月總回饋上限 300 元，刷 5,000 元到頂，超過的部分是 1%。航空、旅行社、指定客運與租車也有 6%；高鐵沒有列入。海外網購是 1.5% 或 3%，官網兩段說法不一致。',
 [R(.5,'*',pay=A,lab='國內一般消費',e='12-31'),R(1,'*',pay=A,q='ubm',lab='國內一般消費',e='12-31'),R(1.5,'sea',lab='海外實體消費',e='12-31'),R(3,'sea',q='ubm',lab='海外實體消費',e='12-31'),R(5,'tra taxi uber agoda booking trip klook kkday',sl='b',q='ubm',lab='交通旅遊加碼',cap=250,e='12-31')],'2027 年的回饋還沒查到公告')
card('ubjp','聯邦','吉鶴卡','現金',[['聯邦 2027 活動','https://activity.ubot.com.tw/2027JiHoCard/index.htm'],['聯邦銀行','https://activity.ubot.com.tw/2026JiHoCard/index.htm'],['寶可孟','https://pokem.tw/ubot-2026h2-cards/']],'#f9dfe2','日系名店 4% 還有大創、松本清、日藥本舖等；UNIQLO、GU 限網路商店和特定門市，這裡不計入。日本用 Apple Pay、Google Pay 感應並登錄另加 2.5%（每月上限 600 元），這裡不計入。日本以外的海外回饋，2027 年還沒查到。',
 [R(1,'*',pay=A,lab='國內一般消費',e=H1),R(1,'kr oth',lab='海外一般消費',e='12-31'),R(2.5,'jp',lab='日幣消費',e=H1),R(2,'* hilife',sl='b',q='jhreg jh2',pay=A,lab='5 週年滿額加碼',cap=600,e='03-31'),R(1,'* jp',sl='c',q='jhauto',pay=A,lab='自動扣繳加碼',s='01-01',e=H1),R(4,'lopia',sl='d',pay='card',lab='日系名店加碼',cap=500,s='01-01',e=H1)])
card('yacard','遠東商銀','樂家+卡','刷卡金',[['遠東商銀','https://www.feib.com.tw/upload/creditcard/YACard/page2.html'],['Roo.Cash','https://roo.cash/blog/feib-ya/'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#e3f0c0','寵物店、動物醫院最高 10%。分兩組各自計算上限：餐廳、誠品、百貨、IKEA 一組；超市、加油、叫車一組。萬家福、愛買、百貨、IKEA、叫車從 2027/1/1 起列入。行動支付是否適用還沒確認。',
 [R(.5,'*',pay=A,lab='一般消費',e=H1),R(2.5,'sea',lab='海外消費',e=H1),R(3.5,'rest wowprime',sl='b',pay='phys',q='yahome ya3000',lab='餐廳加碼',cap=200,per='期',e=H1),R(3.5,'eslite',sl='b',pay='phys',q='yahome ya3000',lab='誠品加碼',cap=200,per='期',e=H1),R(3.5,'ikea global showtime lalaport uni miramar honhui nanfang dream takashimaya',sl='b',pay='phys',q='yahome ya3000',lab='百貨家居加碼',cap=200,per='期',s='01-01',e=H1),R(3.5,'wan amart uber taxi',sl='b',pay='phys',q='yahome ya3000',g='m',lab='超市量販／交通加碼',cap=200,per='期',s='01-01',e=H1),R(3.5,'cpc fpcc simple',sl='b',pay='phys',q='yahome ya3000',g='m',lab='超市量販／加油加碼',cap=200,per='期',e=H1)])
card('lxcard','遠東商銀','樂行卡','刷卡金',[['遠東商銀','https://www.feib.com.tw/upload/creditcard/HWCard/index.html'],['Money101','https://www.money101.com.tw/blog/%E4%BF%A1%E7%94%A8%E5%8D%A1%E5%84%AA%E6%83%A0%E6%83%85%E5%A0%B1'],['理財學伴','https://moneymate.space/convenience-store-creditcard/']],'#cfe3ea','2027 年起國內一般消費從 1% 降為 0.5%，交通和旅遊加碼提高，兩類上限分開算。加碼不能用行動支付或第三方支付。高鐵、台鐵另有登錄活動，這裡不計入。',
 [R(1,'*',pay=A,q='lx3000',lab='國內一般消費',e='12-31'),R(2,'sea',lab='海外消費',e='12-31'),R(2,'cpc fpcc taxi',sl='b',pay='phys',q='lxreg lx3000',lab='交通加碼',cap=300,per='期',e='12-31'),R(.5,'*',pay=A,q='lx3000',lab='國內一般消費',s='01-01',e=H1),R(2,'sea',q='lx3000',lab='海外消費',s='01-01',e=H1),R(4.5,'cpc fpcc npc taxi uber',sl='b',pay='phys',q='lxreg lx3000',lab='交通加碼',cap=400,per='期',s='01-01',e=H1),R(4.5,'klook kkday',sl='b',g='t',pay='phys',q='lxreg lx3000',lab='旅遊加碼',cap=400,per='期',s='01-01',e=H1)])
card('picard','玉山','Pi 拍錢包信用卡','P 幣',[['玉山銀行','https://event.esunbank.com.tw/credit/pi-card/index.html'],['貓的碎碎念','https://murmurcats.com/esunbank-pi/'],['CreditCards','https://creditcards.com.tw/creditcard/pi-wallet-credit-card-cashback/']],'#ffd8ec','超商、全聯沒有回饋。Pi 合作通路很多，這裡只列已確認的 PChome 和全國電子。',
 [R(.3,'* sea',pay=A,lab='一般消費',ex=NC,e='02-28'),R(1,'* sea',pay=A,q='pie',lab='一般消費',ex=NC,e='02-28'),R(.8,'* sea',sl='b',pay=A,q='pie pireg pi1',lab='月刷滿 1 萬加碼',ex=NC,e='02-28'),R(2,'* sea',sl='b',pay=A,q='pie pireg pi3',lab='月刷滿 3 萬加碼',cap=3000,ex=NC,e='02-28'),R(4,'pchome elife',sl='b',pay='pi',q='pie pireg piauto',lab='Pi 拍錢包加碼',cap=300,min=499,e='02-28')])
card('kgeslite','凱基','誠品聯名卡','現金點',[['凱基銀行','https://www.kgibank.com.tw/webpages/eslite-credit-card/index.html'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#efe0c8','誠品店內加碼不含分期，部分門市用 LINE Pay、街口等第三方支付沒有加碼。',[R(.3,'* sea',pay=A,lab='一般消費',e='12-31'),R(2,'* sea',sl='b',q='kges',pay=A,lab='自動扣繳加碼',cap=400,per='期',e='12-31'),R(3.7,'eslite',sl='c',pay='card line jko',q='eslg',lab='誠品店內加碼（金卡）',cap=1400,e='12-31'),R(4.7,'eslite',sl='c',pay='card line jko',q='eslb',lab='誠品店內加碼（黑卡）',cap=4200,e='12-31')],'2027 年的回饋還沒查到公告')
card('allme','中國信託','ALL ME 卡','ALL ME 點',[['中國信託','https://www.ctbcbank.com/content/dam/minisite/long/creditcard/ALLME/promotions.html'],['Beurlife','https://www.beurlife.com/2026/12/best_credit_card_cashback-2027.html']],'#cfe9f7','Hami Pay 掃碼也有加碼。所有加碼合計每月上限 300 點，分期沒有回饋。掃碼適用店家請看官網。',[R(1,'* sea',pay=A,lab='一般消費',e='12-31'),R(1.2,'sea',sl='b',lab='海外實體加碼',e='12-31'),R(2,'pchome',sl='b',pay='card pi',lab='電商加碼',cap=300,e='12-31'),R(3,'711 fami hilife okm',sl='b',pay='pi',lab='Pi 拍錢包掃碼',cap=300,e='12-31'),R(2,'simple watsons cosmed poya elife tlw qsquare miramar honhui chungyo tra taxi',sl='b',pay='pi',lab='Pi 拍錢包掃碼加碼',cap=300,e='12-31')],'2027 年的回饋還沒查到公告')

# 官網頁面看得到、期限寫到 2026 年底，沒有 2027 年內容的卡
SEEN='uniopen allme fbj kgi kgeslite laidian eco bt21 lito panda botgreen fbmomo kanag kanab mylocard mygo hnwebc everyday sunnyjcb sunnyvisa rtjcb ijoyc ubmc ct101 emiao minion'.split()
for c in C:
    if c['id'] in SEEN:c['af']='官網目前只公告到 2026/12/31'
    elif c.get('af')=='2027 年的回饋還沒查到公告':c['af']='官網到年底的期限' if 0 else '還沒在官網找到這張卡的期限與 2027 年回饋'
    if c['id']=='lohasc':c['af']='官網沒寫截止日，2027 年是否延續還沒查到'
    if c['id']=='yuanta':c['af']='官網目前只公告到 2027 年 1 月的結帳日'
WEB=[]
for c in C:c['ok']=int(c['id'] not in WEB)
assert set(WEB)<={c['id'] for c in C}
P={p['id'] for c in CAT for p in c['p']}
for c in CAT:
    for p in c['p']:
        if p['id'] in '711 fami hilife okm simple watsons cosmed poya tlw qsquare miramar honhui chungyo tra taxi'.split():
            p['w']=((p.get('w') or '')+' pi').strip()
for c in C:
    for r in c['rules']:
        for a in r['at']+r.get('ex',[]): assert a in P or a in('*','sea'),(c['id'],a)
        for x in r.get('q',[]): assert x in Q,x
for x in Q: assert any(x in r.get('q',[]) for c in C for r in c['rules']),x
# Reviewed or strictly matched official renewals are an append-only overlay.
from monitored_rules import apply_updates, load, write_cards, HERE
C, updated = apply_updates(C, P, Q, load(HERE/'verified_updates.json','updates'), '2026-12-30')
write_cards(HERE.parent/'cards.json', CAT, Q, C, updated)
print(len(C),len(P),len(Q))
