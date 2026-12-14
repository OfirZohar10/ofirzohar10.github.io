{
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const esc=s=>String(s).replace(/[&<>"']/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[m]);
const D=$('#data')?JSON.parse($('#data').textContent):null;
const CAT=D?Object.fromEntries(D.cats.map(c=>[c.id,c])):{};

function card(t,showCat){
  const host=new URL(t.url).hostname;
  const tags=`<span>${t.free?'חינם + בתשלום':'בתשלום'}</span>${t.hebrew?'<span>עובד בעברית</span>':''}`;
  return `<article class="card${t.pick?' top':''}">
<h3><span class="av">${esc(t.name[0])}<img src="https://www.google.com/s2/favicons?domain=${esc(host)}&sz=64" alt="" loading="lazy" onerror="this.remove()"></span>${esc(t.name)}${t.pick?'<span class="pick">הבחירה שלנו</span>':''}</h3>
${showCat?`<a class="cat-of" href="/${t.cat}/">${esc(CAT[t.cat].name)}</a>`:''}
<p>${esc(t.desc)}</p>
<div class="foot"><div class="tags">${tags}</div><a class="go" href="${esc(t.url)}" target="_blank" rel="noopener">לאתר ←</a></div>
</article>`;
}

/* ---------- home search + filters ---------- */
const q=$('#q'), fr=$('#fr'), he=$('#he');
if(q&&D){
  const res=$('#results'), cats=$('#cats');
  const ok=x=>(!fr.checked||x.free)&&(!he.checked||x.hebrew);
  const run=()=>{
    const t=q.value.trim().toLowerCase();
    for(const a of $$('#cats .ccard')){
      const id=a.getAttribute('href').split('/')[1], all=D.tools.filter(x=>x.cat===id), n=all.filter(ok).length;
      a.querySelector('small').textContent=(fr.checked||he.checked)?`${n} מתוך ${all.length} כלים`:`${all.length} כלים`;
      a.classList.toggle('none',!n);
      const qs=[fr.checked?'free=1':'',he.checked?'he=1':''].filter(Boolean).join('&');
      a.href=`/${id}/`+(qs?'?'+qs:'');
    }
    if(!t){res.hidden=true;cats.hidden=false;return}
    const hits=D.tools.filter(x=>ok(x)&&(x.name+' '+x.desc+' '+CAT[x.cat].name+' '+CAT[x.cat].alias+(x.hebrew?' עברית':'')+(x.free?' חינם חינמי':'')).toLowerCase().includes(t));
    hits.sort((a,b)=>(b.pick|0)-(a.pick|0));
    res.hidden=false;cats.hidden=true;
    res.innerHTML=`<div class="wrap"><div class="sh"><h2>תוצאות חיפוש</h2><p>${hits.length?hits.length+' כלים':''}</p></div>`+
      (hits.length?`<div class="grid">${hits.map(x=>card(x,true)).join('')}</div>`:`<div class="empty">לא מצאנו כלי שמתאים. נסו מילה אחרת או הסירו סינון.</div>`)+
      `<p><button class="go" id="clear">חזרה לכל הקטגוריות</button></p></div>`;
  };
  q.addEventListener('input',run);
  fr.addEventListener('change',run);
  he.addEventListener('change',run);
  res.addEventListener('click',e=>{if(e.target.id==='clear'){q.value='';run();q.focus()}});
  $$('[data-try]').forEach(b=>b.addEventListener('click',()=>{q.value=b.dataset.try;run()}));
  run();
}

/* ---------- category filters ---------- */
if(!q&&fr&&he){
  const P=new URLSearchParams(location.search);fr.checked=P.get('free')==='1';he.checked=P.get('he')==='1';
  const run=()=>{
    let n=0;
    for(const c of $$('.grid .card')){const ok=(!fr.checked||c.dataset.f==='1')&&(!he.checked||c.dataset.he==='1');c.hidden=!ok;if(ok)n++}
    const tot=$$('.grid .card').length;$('#count').textContent=(fr.checked||he.checked)?`${n} מתוך ${tot} כלים`:`${tot} כלים`;
    $('#empty').hidden=!!n;
  };
  fr.addEventListener('change',run);
  he.addEventListener('change',run);
  run();
}

/* ---------- copy link ---------- */
$$('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{
  const old=b.textContent;
  try{await navigator.clipboard.writeText(b.dataset.copy);b.textContent='הקישור הועתק ✓'}
  catch(e){b.textContent=b.dataset.copy}
  setTimeout(()=>b.textContent=old,2200);
}));

/* ---------- quiz ---------- */
const box=$('#qbody');
if(box&&D){
  let st={};
  const dots=n=>`<div class="dots">${[0,1,2].map(i=>`<i class="${i<=n?'on':''}"></i>`).join('')}</div>`;
  const nav=`<div class="qnav"><button data-back>→ חזרה</button><button data-restart>להתחיל מחדש</button></div>`;
  function step(){
    if(!st.c) box.innerHTML=`${dots(0)}<div class="qstep">1. מה אתה רוצה לעשות?</div><div class="opts">${D.cats.map(c=>`<button data-c="${c.id}">${esc(c.ask)}</button>`).join('')}</div>`;
    else if(st.f==null) box.innerHTML=`${dots(1)}<div class="qstep">2. כמה חשוב שיהיה חינמי?</div><div class="opts big"><button data-f="1">רק חינמי (או עם גרסה חינמית)</button><button data-f="0">לא משנה, מוכן לשלם</button></div>${nav}`;
    else if(st.h==null) box.innerHTML=`${dots(2)}<div class="qstep">3. צריך שהכלי יעבוד בעברית?</div><div class="opts big"><button data-h="1">כן, אני רוצה לעבוד בעברית</button><button data-h="0">לא משנה, אנגלית זה בסדר</button></div>${nav}`;
    else{
      const all=D.tools.filter(t=>t.cat===st.c);
      const fit=t=>(st.f!=='1'||t.free)&&(st.h!=='1'||t.hebrew);
      let list=all.filter(fit), note='';
      if(!list.length){list=all;note='<p class="qnote">לא מצאנו כלי שעונה על כל הדרישות, אז אלה האפשרויות הכי קרובות.</p>'}
      list.sort((a,b)=>(b.pick|0)-(a.pick|0)||fit(b)-fit(a));
      const c=CAT[st.c];
      box.innerHTML=`<div class="qstep">ההמלצות שלנו בשבילך</div>${note}<div class="grid">${list.slice(0,3).map(t=>card(t)).join('')}</div><div class="qnav"><a class="go solid" href="/${c.id}/">לכל כלי ה${esc(c.name)} ←</a><button data-restart>להתחיל מחדש</button></div>`;
    }
  }
  box.addEventListener('click',e=>{
    const b=e.target.closest('button');if(!b)return;
    if(b.dataset.c)st.c=b.dataset.c;
    else if(b.dataset.f)st.f=b.dataset.f;
    else if(b.dataset.h)st.h=b.dataset.h;
    else if('back' in b.dataset){if(st.h!=null)st.h=null;else if(st.f!=null)st.f=null;else st.c=null}
    else if('restart' in b.dataset)st={};
    else return;
    step();
    $('#quiz').scrollIntoView({behavior:'smooth',block:'start'});
  });
  step();
}
}
