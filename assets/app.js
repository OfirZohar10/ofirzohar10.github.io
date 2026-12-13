{
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};

/* ---------- filters ---------- */
const q=$('#q'), fr=$('#fr'), he=$('#he');
if(fr) fr.checked=store.get('aifree')==='1';
if(he) he.checked=store.get('aihe')==='1';
function filter(){
  const t=(q?q.value:'').trim().toLowerCase();
  let n=0;
  for(const sec of $$('.cat')){
    let v=0;
    for(const c of sec.querySelectorAll('.card')){
      const ok=(!fr||!fr.checked||c.dataset.f==='1')&&(!he||!he.checked||c.dataset.he==='1')&&(!t||c.dataset.s.includes(t));
      c.hidden=!ok; if(ok)v++;
    }
    sec.hidden=!v; n+=v;
  }
  const parts=[];
  if(fr&&fr.checked)parts.push('עם גרסה חינמית');
  if(he&&he.checked)parts.push('שעובדים בעברית');
  $('#count').textContent=n?`${n} כלים ${parts.join(' ו')}`.trim():'';
  $('#empty').hidden=!!n;
}
q&&q.addEventListener('input',filter);
fr&&fr.addEventListener('change',()=>{store.set('aifree',fr.checked?'1':'0');filter()});
he&&he.addEventListener('change',()=>{store.set('aihe',he.checked?'1':'0');filter()});
$('#reset')&&$('#reset').addEventListener('click',()=>{if(q)q.value='';if(fr)fr.checked=false;if(he)he.checked=false;store.set('aifree','0');store.set('aihe','0');filter()});
if($('.cat'))filter();

/* ---------- quiz ---------- */
const box=$('#qbody');
if(box){
  const cats=JSON.parse($('#qcats').textContent);
  let st={};
  const dots=n=>`<div class="dots">${[0,1,2].map(i=>`<i class="${i<=n?'on':''}"></i>`).join('')}</div>`;
  const nav=back=>`<div class="qnav">${back?'<button data-back>→ חזרה</button>':''}<button data-restart>להתחיל מחדש</button></div>`;
  function step(){
    if(!st.c){
      box.innerHTML=`${dots(0)}<div class="qstep">1. מה אתה רוצה לעשות?</div><div class="opts">${cats.map(c=>`<button data-c="${c.id}">${c.ask}</button>`).join('')}</div>`;
    }else if(st.f==null){
      box.innerHTML=`${dots(1)}<div class="qstep">2. כמה חשוב שיהיה חינמי?</div><div class="opts big"><button data-f="1">רק חינמי (או עם גרסה חינמית)</button><button data-f="0">לא משנה, מוכן לשלם</button></div>${nav(1)}`;
    }else if(st.h==null){
      box.innerHTML=`${dots(2)}<div class="qstep">3. צריך שהכלי יעבוד בעברית?</div><div class="opts big"><button data-h="1">כן, אני רוצה לעבוד בעברית</button><button data-h="0">לא משנה, אנגלית זה בסדר</button></div>${nav(1)}`;
    }else result();
  }
  function result(){
    const all=$$(`.cat[data-c="${st.c}"] .card`);
    const fit=c=>(st.f!=='1'||c.dataset.f==='1')&&(st.h!=='1'||c.dataset.he==='1');
    let list=all.filter(fit), note='';
    if(!list.length){list=all;note='לא מצאנו כלי שעונה על כל הדרישות, אז אלה האפשרויות הכי קרובות.';}
    list.sort((a,b)=>(b.dataset.p-a.dataset.p)||(fit(b)-fit(a)));
    const cat=cats.find(c=>c.id===st.c);
    box.innerHTML=`<div class="qstep">ההמלצות שלנו בשבילך</div>${note?`<p class="qnote">${note}</p>`:''}<div class="grid qres c" style="--h:${cat.h}"></div><div class="qnav c" style="--h:${cat.h}"><a class="go" href="/${cat.id}/">לכל כלי ה${cat.name} ←</a><button data-restart>להתחיל מחדש</button></div>`;
    const g=box.querySelector('.qres');
    for(const c of list.slice(0,3)){const k=c.cloneNode(true);k.hidden=false;g.append(k)}
  }
  box.addEventListener('click',e=>{
    const b=e.target.closest('button');if(!b)return;
    if(b.dataset.c)st.c=b.dataset.c;
    else if(b.dataset.f)st.f=b.dataset.f;
    else if(b.dataset.h)st.h=b.dataset.h;
    else if('back' in b.dataset){if(st.h!=null)st.h=null;else if(st.f!=null)st.f=null;else st.c=null}
    else if('restart' in b.dataset)st={};
    step();
    $('#quiz').scrollIntoView({behavior:'smooth',block:'start'});
  });
  step();
}
}
