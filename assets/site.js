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
    var body=v('msg')+'\n\n— '+v('nome')+' <'+v('email')+'>';
    var to=f.dataset.to,sub=v('assunto'),T=(f.dataset.t||'').split('|'),box=document.getElementById('hire-sent');
    var gm='https://mail.google.com/mail/?view=cm&fs=1&to='+encodeURIComponent(to)+'&su='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body);
    if(box){
      box.hidden=false;box.textContent='';
      var p=document.createElement('p');p.appendChild(document.createTextNode((T[0]||'')+' '));
      var b=document.createElement('b');b.textContent=to;p.appendChild(b);box.appendChild(p);
      var a=document.createElement('a');a.className='pill';a.href=gm;a.target='_blank';a.rel='noopener';a.textContent=T[1]||'Gmail';box.appendChild(a);
      var c=document.createElement('button');c.type='button';c.className='pill ghost';c.textContent=T[2]||'Copy';
      c.addEventListener('click',function(){var txt=to+'\n'+sub+'\n\n'+body;var done=function(){c.textContent=T[3]||'OK'};
        if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(done,function(){})}else{var ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done()}catch(x){}ta.remove()}});
      box.appendChild(c);
    }
    location.href='mailto:'+to+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body);
  });
})();
