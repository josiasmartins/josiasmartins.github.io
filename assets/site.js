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
    location.href='mailto:'+f.dataset.to+'?subject='+encodeURIComponent(v('assunto'))+'&body='+encodeURIComponent(body);
  });
})();
