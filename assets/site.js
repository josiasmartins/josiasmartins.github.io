(function(){
  var mb=document.getElementById('menu'),ul=document.getElementById('links');
  if(mb&&ul){
    mb.addEventListener('click',function(){var o=ul.classList.toggle('open');mb.setAttribute('aria-expanded',o)});
    ul.addEventListener('click',function(e){if(e.target.tagName==='A'){ul.classList.remove('open');mb.setAttribute('aria-expanded','false')}});
  }
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    els.forEach(function(el){io.observe(el)});
  }else els.forEach(function(el){el.classList.add('in')});
  var y=document.getElementById('year');if(y)y.textContent=new Date().getFullYear();
})();
(function(){
  var f=document.getElementById('hire-form');if(!f)return;
  f.addEventListener('submit',function(e){
    e.preventDefault();var ok=true;
    f.querySelectorAll('[required]').forEach(function(i){var bad=!i.value.trim()||(i.type==='email'&&!/^\S+@\S+\.\S+$/.test(i.value));i.classList.toggle('bad',bad);if(bad)ok=false});
    if(!ok)return;
    var v=function(n){return f.elements[n].value.trim()};
    var to=f.dataset.to,api=f.dataset.api,sub=v('assunto'),T=(f.dataset.t||'').split('|'),box=document.getElementById('hire-sent');
    var body=v('msg')+'\n\n— '+v('nome')+' <'+v('email')+'>';
    var btn=f.querySelector('button[type=submit]'),label=btn.textContent;
    var say=function(txt,cls){box.hidden=false;box.className='full sent '+(cls||'');box.textContent='';var p=document.createElement('p');p.textContent=txt;box.appendChild(p);return box};
    var fallback=function(){
      say((T[6]||'')+' '+to,'err');
      var gm='https://mail.google.com/mail/?view=cm&fs=1&to='+encodeURIComponent(to)+'&su='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body);
      var a=document.createElement('a');a.className='pill';a.href=gm;a.target='_blank';a.rel='noopener';a.textContent=T[1]||'Gmail';box.appendChild(a);
      var m=document.createElement('a');m.className='pill ghost';m.href='mailto:'+to+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body);m.textContent='E-mail';box.appendChild(m);
      var c=document.createElement('button');c.type='button';c.className='pill ghost';c.textContent=T[2]||'Copy';
      c.addEventListener('click',function(){var txt=to+'\n'+sub+'\n\n'+body;var done=function(){c.textContent=T[3]||'OK'};
        if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(done,function(){})}else{var ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done()}catch(x){}ta.remove()}});
      box.appendChild(c);
    };
    if(!api){fallback();return}
    btn.disabled=true;btn.textContent=T[4]||'...';
    var ctl=window.AbortController?new AbortController():null,tm=setTimeout(function(){ctl&&ctl.abort()},15000);
    fetch(api,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({nome:v('nome'),email:v('email'),assunto:sub,mensagem:v('msg'),site:f.elements.site?f.elements.site.value:''}),signal:ctl?ctl.signal:undefined})
      .then(function(r){return r.json().then(function(j){return{ok:r.ok&&j.ok}},function(){return{ok:false}})})
      .then(function(r){if(r.ok){say(T[5]||'OK','ok');f.reset()}else{fallback()}})
      .catch(function(){fallback()})
      .then(function(){clearTimeout(tm);btn.disabled=false;btn.textContent=label});
  });
})();

(function(){
  // Atualiza a versao mostrada em cada projeto com a release mais recente do GitHub (cache de 1 h).
  var arts=document.querySelectorAll('article.pj[data-repo]');if(!arts.length||!window.fetch)return;
  var apply=function(a,tag){var b=a.querySelector('.ver b');if(b&&tag)b.textContent=tag};
  arts.forEach(function(a){
    var repo=a.getAttribute('data-repo'),key='rel:'+repo,now=Date.now(),c=null;
    try{c=JSON.parse(localStorage.getItem(key)||'null')}catch(e){}
    if(c&&now-c.t<3600000){apply(a,c.tag);return}
    fetch('https://api.github.com/repos/josiasmartins/'+repo+'/releases/latest',{headers:{Accept:'application/vnd.github+json'}})
      .then(function(r){return r.ok?r.json():null})
      .then(function(j){if(!j||!j.tag_name)return;apply(a,j.tag_name);try{localStorage.setItem(key,JSON.stringify({t:now,tag:j.tag_name}))}catch(e){}})
      .catch(function(){});
  });
})();

(function(){var f=document.getElementById('fab');if(!f)return;var h=document.getElementById('top'),t=document.querySelector(f.getAttribute('href')),show=false,over=false;
function up(){f.hidden=false;f.classList.toggle('off',!show||over)}
if(window.IntersectionObserver){
 new IntersectionObserver(function(e){show=!e[0].isIntersecting;up()}).observe(h);
 if(t)new IntersectionObserver(function(e){over=e[0].isIntersecting;up()}).observe(t);
}else{f.hidden=false}
})();
