{
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const esc=s=>String(s).replace(/[&<>"']/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[m]);
const D=$('#data')?JSON.parse($('#data').textContent):null;
const CAT=D?Object.fromEntries(D.cats.map(c=>[c.id,c])):{};

/* ---------- favorites ---------- */
const FK='aifav';
function favs(){try{return JSON.parse(localStorage.getItem(FK)||'[]')}catch(e){return []}}
function setFavs(a){try{localStorage.setItem(FK,JSON.stringify(a))}catch(e){}}
function syncFavs(){
  const f=favs();
  $$('[data-fav]').forEach(b=>b.setAttribute('aria-pressed',f.includes(b.dataset.fav)));
  const c=$('#favcount'); if(c){c.textContent=f.length;c.hidden=!f.length}
}
let toastT;
function toast(msg){
  let t=$('#toast'); if(!t){t=document.createElement('div');t.id='toast';t.setAttribute('role','status');document.body.append(t)}
  t.textContent=msg;t.classList.add('on');clearTimeout(toastT);toastT=setTimeout(()=>t.classList.remove('on'),2400);
}
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-fav]');if(!b)return;
  e.preventDefault();
  const n=b.dataset.fav, f=favs(), i=f.indexOf(n);
  if(i<0){f.push(n);toast(`${n} נשמר בכלים שלי ♥`)}else{f.splice(i,1);toast(`${n} הוסר מהכלים שלי`)}
  setFavs(f);syncFavs();renderMy();
});

function card(t,showCat,badge){
  const host=new URL(t.url).hostname;
  const tags=`<span>${t.free?'חינם + בתשלום':'בתשלום'}</span>${t.hebrew?'<span>עובד בעברית</span>':''}`;
  return `<article class="card${t.pick?' top':''}" data-name="${esc(t.name)}">
<h3><span class="av">${esc(t.name[0])}<img src="https://www.google.com/s2/favicons?domain=${esc(host)}&sz=64" alt="" loading="lazy" onerror="this.remove()"></span><a class="tname" href="/tools/${esc(t.slug)}/">${esc(t.name)}</a>${badge?`<span class="pick">${badge}</span>`:(t.pick&&!showCat?'<span class="pick">הבחירה שלנו</span>':'')}<button class="fav" type="button" data-fav="${esc(t.name)}" aria-pressed="${favs().includes(t.name)}" aria-label="שמירת ${esc(t.name)} בכלים שלי"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5s-7.5-4.6-9.3-9.5C1.4 7.4 3.7 4 7.2 4c2 0 3.6 1.1 4.8 2.8C13.2 5.1 14.8 4 16.8 4c3.5 0 5.8 3.4 4.5 7-1.8 4.9-9.3 9.5-9.3 9.5z"/></svg></button></h3>
${showCat?`<a class="cat-of" href="/${t.cat}/">${esc(CAT[t.cat].name)}</a>`:''}
<p>${esc(t.desc)} <a class="more-link" href="/tools/${esc(t.slug)}/">עוד על ${esc(t.name)}</a></p>
<div class="foot"><div class="tags">${tags}</div><a class="go" href="${esc(t.aff||t.url)}" target="_blank" rel="${t.aff?'sponsored noopener':'noopener'}">לאתר ←</a></div>
</article>`;
}

/* ---------- tasks, prompt box + form (shared) ---------- */
const BY=D?Object.fromEntries([...D.tools].reverse().map(t=>[t.name,t])):{};
const PREFILL={'ChatGPT':'https://chatgpt.com/?q=','ChatGPT Images':'https://chatgpt.com/?q=','Claude':'https://claude.ai/new?q=','Perplexity':'https://www.perplexity.ai/search?q='};
const norm=s=>s.toLowerCase().replace(/["'״׳`.,!?;:()\[\]\-–—\/\\]/g,' ').replace(/\s+/g,' ').trim();
const TASKS=D?D.tasks.map((t,i)=>({...t,i,nk:t.k.map(norm)})):[];
const GENERIC={n:'המשימה שלך',w:'לא מצאנו כלי ייעודי למשימה הזו, אבל עוזר כללי מתאים כמעט לכל דבר: הוא יכול לכתוב, להסביר, לתכנן ולחפש רעיונות.',t:['ChatGPT','Claude','Gemini'],p:'{q}\nענה בעברית, בצורה ברורה ומסודרת. אם חסר לך מידע, שאל אותי קודם.'};
function sendHref(name,text){return PREFILL[name]?PREFILL[name]+encodeURIComponent(text):BY[name].url}
function buildPrompt(task,raw,vals){
  if(!task.g)return task.p.replace('{q}',raw);
  const v={q:raw,...(vals||{})};
  return task.g.filter(l=>{const ks=[...l.matchAll(/\{(\w+)\}/g)].map(m=>m[1]);return ks.every(k=>(v[k]||'').trim())})
    .map(l=>l.replace(/\{(\w+)\}/g,(_,k)=>v[k].trim())).join('\n');
}
function taskBlock(task,raw,alt,label){
  const tools=task.t.map(n=>BY[n]);
  const prompt=buildPrompt(task,raw,{});
  const badges=['הכי מתאים','אפשרות נוספת','אפשרות נוספת'];
  const form=task.f?`<div class="pform" data-ti="${task.i}" data-raw="${esc(raw)}"><p class="pm"><b>רוצים תשובה מדויקת יותר?</b> מלאו כמה פרטים, והשאלה תתעדכן לבד:</p><div class="pfields">${task.f.map(([k,l,ph])=>`<label><span>${esc(l)}</span><input data-k="${k}" placeholder="${esc(ph)}" autocomplete="off"></label>`).join('')}</div></div>`:'';
  return `<div class="tbox">
<div class="tlabel">${label||(task===GENERIC?'לא זיהינו משימה מוכרת':'המשימה שזיהינו')}</div>
<h2>${esc(task.n)}</h2>
<p class="why">${esc(task.w)}</p>
${alt?`<p class="alt">אולי התכוונת ל: <button type="button" data-task="${alt.i}">${esc(alt.n)}</button></p>`:''}
<div class="grid">${tools.map((t,i)=>card(t,true,badges[i])).join('')}</div>
</div>
<div class="pbox">
<h3>השאלה המוכנה שלך</h3>
${form}
<p class="pm">אפשר גם לערוך את השאלה ישירות. הלחיצה על כפתור מעתיקה את השאלה ופותחת את הכלי.</p>
<textarea id="prompt" rows="7" aria-label="השאלה המוכנה">${esc(prompt)}</textarea>
<div class="sendrow">${tools.map((t,i)=>`<a class="go${i?'':' solid'}" data-send="${esc(t.name)}" href="${esc(sendHref(t.name,prompt))}" target="_blank" rel="noopener">${PREFILL[t.name]?'שליחה ל-':'העתקה ופתיחה ב-'}${esc(t.name)} ←</a>`).join('')}<button class="go" type="button" data-copyp>העתקה בלבד</button></div>
<p class="pm" id="sent" aria-live="polite"></p>
<p class="login-tip"><b>פעם ראשונה בכלי?</b> התחברו עם "המשך עם Google". הדפדפן יזכור אתכם, ומהפעם הבאה השאלה תיפתח ישר, בלי התחברות.</p>
</div>`;
}
function syncSend(text){for(const a of $$('[data-send]'))a.href=sendHref(a.dataset.send,text)}
document.addEventListener('input',e=>{
  const inp=e.target;
  if(inp.id==='prompt'){syncSend(inp.value);return}
  const f=inp.closest&&inp.closest('.pform'); if(!f)return;
  const vals={}; f.querySelectorAll('[data-k]').forEach(x=>vals[x.dataset.k]=x.value);
  const text=buildPrompt(TASKS[+f.dataset.ti],f.dataset.raw,vals);
  $('#prompt').value=text; syncSend(text);
});
document.addEventListener('click',async e=>{
  const el=e.target.closest('[data-send],[data-copyp]');if(!el)return;
  const text=$('#prompt').value, msg=$('#sent');
  try{await navigator.clipboard.writeText(text);msg.textContent='השאלה הועתקה ✓'+('send' in el.dataset?' אם היא לא מופיעה בכלי, הדביקו אותה עם Ctrl+V (בטלפון: לחיצה ארוכה ← הדבקה).':'')}
  catch(x){msg.textContent='לא הצלחנו להעתיק אוטומטית. סמנו את השאלה והעתיקו ידנית.'}
});

/* ---------- smart search + filters (home) ---------- */
const q=$('#q'), fr=$('#fr'), he=$('#he');
if(q&&D){
  const res=$('#results'), cats=$('#cats');
  const vars=t=>{const v=[t];let x=t;for(let i=0;i<2&&x.length>3&&'והבלמשכ'.includes(x[0]);i++){x=x.slice(1);v.push(x)}return v};
  const ok=x=>(!fr.checked||x.free)&&(!he.checked||x.hebrew);
  let forced=null;
  function score(t,nq,toks){
    let s=0;
    for(const k of t.nk){
      if(k.includes(' ')){if(nq.includes(k))s+=3;continue}
      for(const tv of toks){
        if(tv.some(v=>v===k)){s+=2;break}
        if(k.length>=4&&tv.some(v=>v.length>=4&&(v.startsWith(k)||k.startsWith(v)))){s+=1;break}
      }
    }
    return s;
  }
  function counts(){
    for(const a of $$('#cats .ccard')){
      const id=a.getAttribute('href').split('/')[1].split('?')[0], all=D.tools.filter(x=>x.cat===id), n=all.filter(ok).length;
      a.querySelector('small').textContent=(fr.checked||he.checked)?`${n} מתוך ${all.length} כלים`:`${all.length} כלים`;
      a.classList.toggle('none',!n);
      const qs=[fr.checked?'free=1':'',he.checked?'he=1':''].filter(Boolean).join('&');
      a.href=`/${id}/`+(qs?'?'+qs:'');
    }
  }
  function run(){
    counts();
    const raw=q.value.trim(), nq=norm(raw);
    if(nq.length<2){res.hidden=true;cats.hidden=false;forced=null;return}
    const toks=nq.split(' ').map(vars);
    const ranked=TASKS.map(t=>({t,s:score(t,nq,toks)})).filter(x=>x.s>0).sort((a,b)=>b.s-a.s);
    let task=forced!=null?TASKS[forced]:(ranked[0]&&ranked[0].t);
    const alt=ranked.find(x=>x.t!==task&&x.s>=((ranked[0]||{}).s||0)*0.6);
    const hits=D.tools.filter(x=>ok(x)&&(x.name+' '+x.desc+' '+CAT[x.cat].name+' '+CAT[x.cat].alias).toLowerCase().includes(nq));
    const nameHit=D.tools.some(x=>x.name.toLowerCase()===nq);
    if(nameHit) task=null;
    if(!task&&!hits.length) task=GENERIC;
    const more=hits.filter(x=>!task||!task.t.includes(x.name)).sort((a,b)=>(b.pick|0)-(a.pick|0)).slice(0,task?6:30);
    res.hidden=false;cats.hidden=true;
    res.innerHTML=`<div class="wrap">${task?taskBlock(task,raw,alt&&alt.t):''}`+
      (more.length?`<div class="sh" style="margin-top:28px"><h2>${task?'כלים נוספים שקשורים לחיפוש':'תוצאות חיפוש'}</h2><p>${more.length} כלים</p></div><div class="grid">${more.map(x=>card(x,true)).join('')}</div>`:'')+
      `<p style="margin-top:24px"><button class="go" type="button" id="clear">חזרה לכל הקטגוריות</button></p></div>`;
  }
  let tm;
  q.addEventListener('input',()=>{forced=null;clearTimeout(tm);tm=setTimeout(run,180)});
  q.addEventListener('keydown',e=>{if(e.key==='Enter'){clearTimeout(tm);run()}});
  fr.addEventListener('change',run);
  he.addEventListener('change',run);
  res.addEventListener('click',e=>{
    const el=e.target.closest('button,a');if(!el)return;
    if(el.id==='clear'){q.value='';forced=null;run();q.focus();return}
    if(el.dataset.task){forced=+el.dataset.task;run();res.scrollIntoView({behavior:'smooth'})}
  });
  $$('[data-try]').forEach(b=>b.addEventListener('click',()=>{q.value=b.dataset.try;forced=null;run()}));
  run();
}

/* ---------- prompt generator page ---------- */
const pg=$('#pgen');
if(pg&&D){
  const list=TASKS.filter(t=>t.f);
  const chips=$('#pchips'), out=$('#pout');
  chips.innerHTML=list.map(t=>`<button type="button" data-pt="${t.i}" aria-pressed="false">${esc(t.n)}</button>`).join('');
  function show(i,scroll){
    const t=TASKS[i];
    chips.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.pt===i));
    out.innerHTML=taskBlock(t,'',null,'מחולל פרומפטים');
    syncFavs();
    try{history.replaceState(null,'','#t'+i)}catch(e){}
    if(scroll)out.scrollIntoView({behavior:'smooth',block:'start'});
    const first=out.querySelector('.pform input'); if(first&&scroll)first.focus({preventScroll:true});
  }
  chips.addEventListener('click',e=>{const b=e.target.closest('[data-pt]');if(b)show(+b.dataset.pt,true)});
  const h=location.hash.match(/^#t(\d+)$/);
  show(h&&TASKS[+h[1]]&&TASKS[+h[1]].f?+h[1]:list[0].i,false);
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

/* ---------- my toolbox page + compare ---------- */
let cmpSel=null;
function compareHTML(list){
  if(list.length<2)return '';
  const names=list.map(t=>t.name);
  if(!cmpSel)cmpSel=names.slice(0,3);
  cmpSel=cmpSel.filter(n=>names.includes(n));
  const sel=list.filter(t=>cmpSel.includes(t.name));
  const tasksOf=t=>D.tasks.filter(k=>k.t.includes(t.name)).map(k=>k.n);
  const row=(label,f)=>`<tr><th scope="row">${label}</th>${sel.map(t=>`<td>${f(t)}</td>`).join('')}</tr>`;
  const table=sel.length<2?`<p class="pm">בחרו לפחות 2 כלים להשוואה.</p>`:`<div class="scroll"><table class="cmp"><thead><tr><th></th>${sel.map(t=>`<th scope="col"><span class="av">${esc(t.name[0])}<img src="https://www.google.com/s2/favicons?domain=${esc(new URL(t.url).hostname)}&sz=64" alt="" onerror="this.remove()"></span>${esc(t.name)}</th>`).join('')}</tr></thead><tbody>
${row('קטגוריה',t=>`<a href="/${t.cat}/">${esc(CAT[t.cat].name)}</a>`)}
${row('מה הוא עושה',t=>esc(t.desc))}
${row('מחיר',t=>t.free?'<span class="yes">חינם + בתשלום</span>':'בתשלום')}
${row('עברית',t=>t.hebrew?'<span class="yes">✓ עובד בעברית</span>':'<span class="no">פחות מתאים</span>')}
${row('המלצה שלנו',t=>t.pick?'<span class="yes">★ הבחירה שלנו בקטגוריה</span>':'—')}
${row('מתאים במיוחד ל',t=>{const k=tasksOf(t);return k.length?k.slice(0,4).map(esc).join('<br>'):'—'})}
${row('',t=>`<a class="go" href="${esc(t.url)}" target="_blank" rel="noopener">לאתר ←</a>`)}
</tbody></table></div>`;
  return `<section class="cmpbox"><h2>השוואה בין הכלים שלי</h2><p class="pm">בחרו עד 4 כלים:</p>
<div class="pchips">${list.map(t=>`<button type="button" data-cmp="${esc(t.name)}" aria-pressed="${cmpSel.includes(t.name)}">${esc(t.name)}</button>`).join('')}</div>${table}</section>`;
}
function renderMy(){
  const box=$('#mylist'); if(!box||!D)return;
  const f=favs(), BY=Object.fromEntries([...D.tools].reverse().map(t=>[t.name,t]));
  const list=f.map(n=>BY[n]).filter(Boolean);
  box.innerHTML=list.length
    ?`<div class="sh"><h2>${list.length} כלים שמורים</h2><p><button class="go" type="button" id="clearfav">ניקוי הרשימה</button></p></div><div class="grid">${list.map(t=>card(t,true)).join('')}</div>${compareHTML(list)}`
    :`<div class="empty-my"><div class="big">♡</div><h2>עדיין לא שמרתם כלים</h2><p>לוחצים על הלב שליד כל כלי, והוא יופיע כאן. ככה כל הכלים שאתם אוהבים נמצאים במקום אחד, ואפשר גם להשוות ביניהם.</p><a class="go solid" href="/#cats">לכל הקטגוריות ←</a></div>`;
}
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-cmp]');if(!b)return;
  const n=b.dataset.cmp, i=cmpSel.indexOf(n);
  if(i>=0)cmpSel.splice(i,1);else{if(cmpSel.length>=4){toast('אפשר להשוות עד 4 כלים');return}cmpSel.push(n)}
  renderMy(); const c=$('.cmpbox'); if(c)c.scrollIntoView({block:'nearest'});
});
document.addEventListener('click',e=>{if(e.target.id==='clearfav'){setFavs([]);syncFavs();renderMy()}});
renderMy();
syncFavs();

/* ---------- app (PWA) ---------- */
if('serviceWorker' in navigator){window.addEventListener('load',()=>navigator.serviceWorker.register('/sw.js').catch(()=>{}))}
let installEvt=null;
const inst=$('#install'), standalone=matchMedia('(display-mode: standalone)').matches||navigator.standalone;
if(inst&&standalone)inst.hidden=true;
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();installEvt=e});
window.addEventListener('appinstalled',()=>{if(inst)inst.hidden=true;toast('מצפן AI הותקן ✓')});
inst&&inst.addEventListener('click',async()=>{
  if(installEvt){installEvt.prompt();await installEvt.userChoice.catch(()=>{});installEvt=null;return}
  const d=$('#installHelp'); if(!d)return;
  const ua=navigator.userAgent, ios=/iPhone|iPad|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
  const inapp=/FBAN|FBAV|Instagram|WhatsApp|Line\/|Snapchat|TikTok|musical_ly/i.test(ua);
  const os=inapp?'inapp':ios?'ios':/Android/i.test(ua)?'android':'desktop';
  d.querySelectorAll('.os').forEach(x=>x.hidden=x.dataset.os!==os);
  const all=$('#osall'); all.parentElement.hidden=false;
  all.onclick=()=>{d.querySelectorAll('.os').forEach(x=>x.hidden=false);all.parentElement.hidden=true};
  if(d.showModal)d.showModal();
});

/* ---------- home: more categories, strip scroll ---------- */
const mc=$('#morecats');
mc&&mc.addEventListener('click',()=>{
  const g=$('#cgrid'), open=g.classList.toggle('limited')===false;
  mc.setAttribute('aria-expanded',open);
  mc.textContent=open?'פחות קטגוריות ↑':`עוד ${$$('#cgrid .extra').length} קטגוריות ↓`;
});
$$('[data-scroll]').forEach(b=>b.addEventListener('click',()=>{
  const r=$('#srow'); r.scrollBy({left:-(+b.dataset.scroll)*r.clientWidth*0.8,behavior:'smooth'});
}));


/* ---------- mobile menu ---------- */
const mb=$('#menubtn'), mn=$('#mnav');
if(mb&&mn){
  const set=o=>{mn.hidden=!o;mb.setAttribute('aria-expanded',o)};
  mb.addEventListener('click',e=>{e.stopPropagation();set(mn.hidden)});
  document.addEventListener('click',e=>{if(!mn.hidden&&!mn.contains(e.target))set(false)});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!mn.hidden){set(false);mb.focus()}});
  const here=location.pathname;
  mn.querySelectorAll('a').forEach(a=>{if(a.getAttribute('href')===here)a.setAttribute('aria-current','page')});
}

/* ---------- all-tools filter ---------- */
const tq=$('#tq');
tq&&tq.addEventListener('input',()=>{
  const v=tq.value.trim().toLowerCase();
  $$('.tgroup').forEach(g=>{let n=0;g.querySelectorAll('li').forEach(li=>{const ok=!v||li.textContent.toLowerCase().includes(v);li.hidden=!ok;if(ok)n++});g.hidden=!n});
  $('#az').hidden=!!v;
});
}