/* UGC Kickstarter, site behaviour: nav, reveal, click-to-load videos, cookie consent */
(function(){
  'use strict';
  var KEY='ugck_consent_v1';

  // ---------- mobile nav ----------
  var burger=document.querySelector('.burger'), nav=document.querySelector('.nav');
  if(burger&&nav){burger.addEventListener('click',function(){
    var o=nav.classList.toggle('open'); burger.setAttribute('aria-expanded',o?'true':'false');
  });}

  // ---------- reveal on scroll ----------
  var rv=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.12});
    rv.forEach(function(el){io.observe(el)});
  } else {rv.forEach(function(el){el.classList.add('in')});}

  // ---------- hand-drawn circle: always a full, closed oval ----------
  function drawOvals(){
    document.querySelectorAll('.hl').forEach(function(h){
      var old=h.querySelector('svg'); if(old) old.remove();
      var w=h.offsetWidth,hh=h.offsetHeight; if(!w||!hh) return;
      var padX=12,padY=8,W=w+padX*2,H=hh+padY*2,ns='http://www.w3.org/2000/svg';
      var svg=document.createElementNS(ns,'svg'); svg.setAttribute('viewBox','0 0 '+W+' '+H);
      svg.setAttribute('width',W); svg.setAttribute('height',H); svg.setAttribute('aria-hidden','true');
      svg.style.left=(-padX)+'px'; svg.style.top=(-padY)+'px';
      var cx=W/2,cy=H/2,rx=W/2-4,ry=H/2-4;
      var p=document.createElementNS(ns,'path');
      p.setAttribute('d','M '+(cx-rx*0.15)+' '+(cy-ry)+' A '+rx+' '+ry+' 0 1 0 '+(cx-rx*0.15)+' '+(cy+ry)+' A '+rx+' '+ry+' 0 1 0 '+(cx-rx*0.15+0.01)+' '+(cy-ry));
      svg.appendChild(p); h.appendChild(svg);
      var L=p.getTotalLength()+2;
      if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches){return;}
      p.style.strokeDasharray=L; p.style.strokeDashoffset=L;
      p.getBoundingClientRect();
      p.style.transition='stroke-dashoffset 1.2s ease .3s'; p.style.strokeDashoffset=0;
    });
  }
  
  

  // ---------- screenshot lightbox ----------
  var lb=document.createElement('div'); lb.className='lb'; lb.setAttribute('role','dialog'); lb.setAttribute('aria-label','Screenshot');
  lb.innerHTML='<button type="button" aria-label="Close">&times;</button><img alt=""><p></p>'; document.body.appendChild(lb);
  function closeLb(){lb.classList.remove('show');}
  lb.addEventListener('click',closeLb); document.addEventListener('keydown',function(e){if(e.key==='Escape')closeLb();});
  document.querySelectorAll('.proof figure, .jobs figure').forEach(function(f){
    var box=f.querySelector('.img'); if(!box) return; box.setAttribute('tabindex','0'); box.setAttribute('role','button'); box.setAttribute('aria-label','Enlarge screenshot');
    function open(){var im=box.querySelector('img'); lb.querySelector('img').src=im.src; lb.querySelector('img').alt=im.alt;
      var c=f.querySelector('figcaption'); lb.querySelector('p').textContent=c?c.textContent.replace(/^(.*?)([A-Z])/,'$1 · $2'):''; lb.classList.add('show');}
    box.addEventListener('click',open); box.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();open();}});
  });

  // ---------- click-to-load YouTube (no third-party request before click) ----------
  document.querySelectorAll('.vid[data-yt]').forEach(function(box){
    var b=box.querySelector('button'); if(!b) return;
    b.addEventListener('click',function(){
      var f=document.createElement('iframe');
      f.src='https://www.youtube-nocookie.com/embed/'+box.getAttribute('data-yt')+'?autoplay=1&rel=0';
      f.allow='accelerometer; autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.allowFullscreen=true; f.title=box.getAttribute('data-title')||'Video'; f.loading='lazy';
      box.innerHTML=''; box.appendChild(f);
    });
  });

  // ---------- consent ----------
  function read(){try{return JSON.parse(localStorage.getItem(KEY)||'null');}catch(e){return null;}}
  function write(c){try{localStorage.setItem(KEY,JSON.stringify(c));}catch(e){}}
  function apply(c){
    window.UGCK_CONSENT=c||{necessary:true,statistics:false,marketing:false};
    document.dispatchEvent(new CustomEvent('ugck:consent',{detail:window.UGCK_CONSENT}));
    if(c&&c.marketing) loadMarketing();
  }

  // Marketing hook. Meta Pixel is only loaded after the visitor opts in to marketing cookies.
  // To activate: paste the Pixel ID (from Meta Events Manager) below. Leave '' to keep it off.
  var META_PIXEL_ID='';
  var pixelLoaded=false;
  function loadMarketing(){
    if(pixelLoaded||!META_PIXEL_ID) return; pixelLoaded=true;
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    window.fbq('init',META_PIXEL_ID); window.fbq('track','PageView');
  }

  var banner;
  function build(){
    banner=document.createElement('div');
    banner.className='cb'; banner.setAttribute('role','dialog'); banner.setAttribute('aria-label','Cookie settings');
    banner.innerHTML=
      '<h4>Your privacy, your call</h4>'+
      '<p>We use necessary cookies to run this site. With your OK we also use statistics and marketing cookies to see what works and to show relevant ads. You can change this any time. <a href="/cookies/">Cookie Policy</a></p>'+
      '<div class="manage">'+
        '<label><div><b>Necessary</b><span>Keeps the site working and remembers this choice. Always on.</span></div><input type="checkbox" checked disabled></label>'+
        '<label><div><b>Statistics</b><span>Anonymous visit data so we can improve the site.</span></div><input type="checkbox" id="cb-st"></label>'+
        '<label><div><b>Marketing</b><span>Lets Meta (Facebook, Instagram) measure and personalize our ads.</span></div><input type="checkbox" id="cb-mk"></label>'+
      '</div>'+
      '<div class="btns">'+
        '<button class="btn btn-primary" data-a="all">Accept all</button>'+
        '<button class="btn btn-ghost" data-a="none">Reject non-essential</button>'+
        '<button class="btn btn-ghost" data-a="manage">Manage</button>'+
      '</div>';
    document.body.appendChild(banner);
    banner.addEventListener('click',function(e){
      var a=e.target.getAttribute&&e.target.getAttribute('data-a'); if(!a) return;
      if(a==='manage'){
        if(banner.classList.contains('open')){save(document.getElementById('cb-st').checked,document.getElementById('cb-mk').checked);}
        else{banner.classList.add('open');e.target.textContent='Save choices';}
        return;
      }
      save(a==='all',a==='all');
    });
  }
  function save(st,mk){
    var c={necessary:true,statistics:!!st,marketing:!!mk,ts:new Date().toISOString()};
    write(c); apply(c); if(banner) banner.classList.remove('show','open');
  }
  function open(){
    if(!banner) build();
    var c=read()||{};
    document.getElementById('cb-st').checked=!!c.statistics;
    document.getElementById('cb-mk').checked=!!c.marketing;
    banner.classList.add('show','open');
    var m=banner.querySelector('[data-a=manage]'); if(m) m.textContent='Save choices';
  }
  window.UGCK_openCookieSettings=open;
  document.addEventListener('click',function(e){
    var t=e.target.closest&&e.target.closest('[data-cookie-settings]'); if(t){e.preventDefault();open();}
  });

  var existing=read();
  if(existing){apply(existing);} else {apply(null); build(); banner.classList.add('show');}
})();

/* mobile sticky CTA: only after the stats strip (home) or after the hero (other pages) */
(function(){var m=document.querySelector('.mbar');if(!m)return;var t=document.querySelector('.stats')||document.querySelector('.hero');if(!t){m.classList.add('show');return}
function f(){var r=t.getBoundingClientRect();m.classList.toggle('show',r.bottom<window.innerHeight*0.6)}
window.addEventListener('scroll',f,{passive:true});window.addEventListener('resize',f);f();})();
