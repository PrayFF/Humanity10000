'use strict';
const html=document.documentElement, root=html.dataset.root, url=new URL(location.href);
const $=s=>document.querySelector(s), node=(name,text,cl='')=>{
  let el=document.createElement(name); el.textContent=text; el.className=cl;return el;
};
let lang=url.searchParams.get('lang');
try { lang ||= localStorage.getItem('language') } catch {}
let j=(lang||navigator.language).startsWith('zh')?0:1, refresh=()=>{};
const T=(z,en)=>[z,en][j];
function switchLang(sync) {
  html.lang=T('zh-CN','en');
  if(sync){
    url.searchParams.set('lang',T('zh','en'));
    history.replaceState(null,'',url);
    try {localStorage.setItem('language',T('zh','en'))}catch{}
  }
  refresh();
}
switchLang(false);
$('.lang').onclick=()=>{j=1-j;url.hash=location.hash;switchLang(true)};
if($('#share')) $('#share').onclick=async()=>{
  const link=new URL(location.pathname,location.origin).href;
  try {await navigator.clipboard.writeText(link);$('#notice').textContent=T('已复制链接','Link copied')}
  catch {$('#notice').textContent=link}
};
const cache=new Map();
function load(part){
  if(!cache.has(part)) cache.set(part,fetch(root+'index/'+part+'.json').then(r=>{
    if(!r.ok) throw Error(r.status);return r.json();
  }).catch(e=>{cache.delete(part);throw e}));
  return cache.get(part);
}
const form=$('#search'), qp=url.searchParams, list=$('#results'), pages=$('#pages'), count=$('#count');
const words=s=>s.normalize('NFKC').toLowerCase().match(/[a-z0-9]+|[一-鿿]+/gu)||[];
const fail=()=>count.textContent=T('索引加载失败，请刷新重试。','Index unavailable. Please reload.');
let serial=0,timer;
async function browse(){
  const {domains,tags,kinds,rows}=await load('meta');
  function setup(){
    const options={
      tier:[100,1000,10000].map(v=>[v,'Humanity '+v.toLocaleString('en')]),
      domain:domains.map((d,i)=>[i+1,d[j]]),tag:tags.map((d,i)=>[i,d[j]]),
      end:[...new Set(rows.map(r=>r[2]))].sort().map(y=>[y,y]),
      kind:Object.entries(kinds).map(([k,v])=>[k,v[j]])
    };
    for(let [key,values] of Object.entries(options)){
      const select=form.elements[key];
      select.replaceChildren(new Option(T('全部','All'),''),...values.map(([v,l])=>new Option(l,v)));
      select.value=qp.get(key)||'';
      if(select.selectedIndex<0){select.value='';qp.delete(key)}
    }
    form.elements.q.value=(qp.get('q')||'').slice(0,90);
    form.elements.featured.checked=qp.get('featured')==='1';
    draw().catch(fail)
  }
  async function draw(){
    let seq=++serial, page=Math.max(1,parseInt(qp.get('page'))||1);
    const query=words(form.elements.q.value), limit=Number(qp.get('tier'))||10000;
    let hits=rows.map((_,i)=>i).filter(i=>i<limit&&['domain','tag','end','kind','featured'].every((key,x)=>!qp.get(key)||String(rows[i][x])===qp.get(key)));
    let grams=new Set();
    for(let w of query){
      const n=Math.min(3,w.length);
      for(let k=0;k<=w.length-n;k++)grams.add(w.slice(k,k+n))
    }
    const postings=await Promise.all([...grams].map(async g=>{
      const b=[...g].reduce((n,c)=>n+c.codePointAt(0),0)%256;
      return new Set((await load('s'+b))[g]||[]);
    }));
    for(const set of postings)hits=hits.filter(i=>set.has(i));
    const item=async i=>(await load('p'+Math.floor(i/24)))[i%24];
    if(query.some(w=>w.length>3)){
      const match=await Promise.all(hits.map(async i=>{
        const r=rows[i],tokens=words([...(await item(i)),...domains[r[0]-1],...tags[r[1]]].join(' '));
        return query.every(w=>tokens.some(x=>x.includes(w)))
      }));
      hits=hits.filter((_,i)=>match[i]);
    }
    const n=Math.max(1,Math.ceil(hits.length/12));page=Math.min(page,n);
    let display=await Promise.all(hits.slice(12*(page-1),12*page).map(async i=>{
      const data=await item(i),r=rows[i],a=node('a','','row');
      a.href=root+'q/'+data[0]+'/';
      a.append(node('small',data[0]),node('strong',data[j+1]),node('em',tags[r[1]][j]),node('small',r[2]),node('span','↗','arrow'));
      return a;
    }));
    if(seq!==serial)return;
    list.replaceChildren(...display);pages.replaceChildren();
    count.textContent=(hits.length?hits.length+T(' 道问题',' questions'):T('没有匹配结果，请放宽筛选条件。','No matches. Try a broader search.'))+
      (limit>rows.length?T(' · 此层正在扩建，包含已发布的上层问题。',' · In development. Includes earlier collections.'):'');
    if(n>1){
      for(const [target,name] of [[page-1,T('上一页','Previous')],[page+1,T('下一页','Next')]]){
        let b=node('button',name);b.disabled=target<1||target>n;
        b.onclick=()=>{qp.set('page',target);history.replaceState(null,'',url);draw().catch(fail);count.scrollIntoView()};
        pages.append(b)
      }
      pages.firstChild.after(node('small',page+' / '+n))
    }
  }
  form.onsubmit=e=>e.preventDefault();
  form.oninput=()=>{
    for(const k of ['domain','tier','tag','end','kind','featured','q','page'])qp.delete(k);
    for(const [k,v] of new FormData(form))if(v)qp.set(k,v);
    history.replaceState(null,'',url);clearTimeout(timer);++serial;timer=setTimeout(()=>draw().catch(fail),120)
  };
  form.onreset=e=>{e.preventDefault();url.search='';switchLang(true)};
  refresh=setup;setup()
}
if(form)browse().catch(fail);
