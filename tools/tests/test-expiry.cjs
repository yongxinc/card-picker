'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const root=path.resolve(__dirname,'../..'),data=JSON.parse(fs.readFileSync(path.join(root,'cards.json'))),html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const rule=(e,extra={})=>({sl:'a',r:2,at:['*'],pay:['card'],lab:'測試回饋',e,...extra});
const card=(id,rules)=>({id,b:'測試銀行',n:id,rules,src:[]});
function harness(cards,now='2026-12-29T14:00:00Z',held=cards.map(c=>c.id)){
 const map=new Map(),stored={cards:held};
 class FakeDate extends Date{constructor(...a){super(...(a.length?a:[now]))}static now(){return +new Date(now)}}
 const element=id=>{if(!map.has(id))map.set(id,{id,value:'',hidden:false,innerHTML:'',textContent:'',dataset:{},style:{},addEventListener(){},setAttribute(){},classList:{toggle(){}},querySelectorAll(){return[]}});return map.get(id)};
 const document={getElementById:element,documentElement:{dataset:{}},addEventListener(){},querySelectorAll(){return[]},querySelector(){return null}};
 const ctx={console,TextEncoder,TextDecoder,document,localStorage:{getItem:()=>JSON.stringify(stored),setItem(){}},Date:FakeDate,Intl,crypto:require('node:crypto').webcrypto,addEventListener(){},matchMedia:()=>({matches:true}),btoa:s=>Buffer.from(s,'binary').toString('base64'),atob:s=>Buffer.from(s,'base64').toString('binary'),scrollTo(){},setTimeout(){},confirm:()=>true};
 const s=html.match(/<script>([\s\S]*?)<\/script>/)[1],at=s.lastIndexOf("(async()=>{try{const r=await fetch('cards.json'");
 vm.createContext(ctx);vm.runInContext(s.slice(0,at)+'D=JSON.parse('+JSON.stringify(JSON.stringify({...data,cards}))+');globalThis.a={expiryGroups,expiryAlarms,expiryNotice,expiryPage,expiry,calData,ics,monitorRender,today,get D(){return D}};}',ctx);
 return{a:ctx.a,element};
}
const toJSON=x=>JSON.parse(JSON.stringify(x));
test('Taiwan midnight and year-end groups',()=>{
 const cs=[card('a',[rule('2026-12-31')])],{a}=harness(cs,'2026-12-31T16:00:00Z');
 assert.equal(a.today(),'2027-01-01');const g=a.expiryGroups(a.D.cards,a.today())[0];
 assert.equal(g.days,-1);assert.equal(g.nextActive,0);
});
test('Exact renewal requires all fields and next day coverage',()=>{
 const r=rule('2026-12-31'),cs=[card('same',[r,rule('2027-06-30',{s:'2027-01-01'})]),card('changed',[r,rule('2027-06-30',{s:'2027-01-01',r:1})]),card('gap',[r,rule('2027-06-30',{s:'2027-01-02'})])],{a}=harness(cs);
 const g=a.expiryGroups(a.D.cards,a.today());assert.equal(g.length,3);
 assert.equal(g.find(x=>x.c.id==='same').renewed,1);
 assert.equal(g.find(x=>x.c.id==='changed').missing.length,1);
 assert.equal(g.find(x=>x.c.id==='gap').nextActive,0);
});
test('Calendar skips past alarms; 30/7/1/0 days before',()=>{
 const {a}=harness([card('a',[rule('2026-12-31')])]);
 assert.deepEqual(toJSON(a.expiryAlarms('2026-12-31','2026-12-01')),['-P29DT15H','-P6DT15H','-PT15H','PT9H']);
 assert.deepEqual(toJSON(a.expiryAlarms('2026-12-31','2026-12-29')),['-PT15H','PT9H']);
 const o=a.ics({end:true});assert.equal(o.n,1);assert(o.txt.includes('TRIGGER:-PT15H'));assert(o.txt.includes('TRIGGER:PT9H'));assert(!o.txt.includes('TRIGGER:-P6DT15H'));
});
test('Only held cards appear in personal banner and calendar',()=>{
 const cs=[card('a',[rule('2026-12-31')]),card('b',[rule('2026-12-31')])],{a,element}=harness(cs,undefined,['a']);
 a.expiryNotice();assert.equal(element('expiryNotice').hidden,false);assert(element('expiryNoticeText').textContent.startsWith('1 張'));
 assert.equal(a.ics({end:true}).n,1);a.expiryPage();assert(element('expirySummary').textContent.includes('1 組'));
 element('expiryScope').value='all';a.expiryPage();assert(element('expirySummary').textContent.includes('2 組'));
});
test('Blank status does not claim official check',()=>{
 const {a,element}=harness([]);a.monitorRender({checked_at:null,sources:[]});
 assert(element('monitorSummary').textContent.includes('尚無已發布'));
 a.monitorRender({checked_at:'2026-12-29T10:00:00+08:00',sources:[{cards:[],status:'error',url:'javascript:evil'}]});
 assert(element('monitorDetails').innerHTML.includes('讀取失敗'));assert(!element('monitorDetails').innerHTML.includes('javascript:evil'));
});
