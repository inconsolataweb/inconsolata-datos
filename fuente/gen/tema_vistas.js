// ------------------------------------------------------------------ vistas especiales (mucho más, EXTRA!, metablog)
var MES3=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'];
var STOP=' a al ante bajo con contra de del desde durante el en entre hacia hasta la las lo los para por que qué se según sin sobre su sus tras un una unos unas y o e u ni como cómo cuando dónde donde es son está están más muy the of and to in for on with ';
function fold(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/^the\s+/,'').replace(/[^a-z0-9]+/g,' ').trim();}
// especial al que pertenece una pieza por sus etiquetas (catálogo: espt = {slug: [tema, etiqueta, …]})
function espDeEtq(et){var C=(typeof cat0!=='undefined'&&cat0)||{},T=C.espt||{};if(!et||!et.length)return '';var f=et.map(fold);
 for(var sl in T){if(T[sl].slice(1).some(function(g){return f.indexOf(fold(g))>=0;}))return sl;}return '';}
function espNom(sl){var C=(typeof cat0!=='undefined'&&cat0)||{};return (C.esp&&C.esp[sl])||'Especial';}
function espSym(sl){if(typeof ESPI!=='undefined'&&ESPI[sl])return ESPI[sl];var C=(typeof cat0!=='undefined'&&cat0)||{},tn=((C.espt||{})[sl]||[])[0],ti=(C.temas||[]).findIndex(function(t){return t.n===tn||t.e===sl;});return ti>=0?TS[ti]:'i-info';}
// móvil: las piezas del mucho más, una a una a pantalla completa (deslizando), o en lista
function visorMM(n){var box=document.getElementById('items');if(!box)return;var modo='visor';try{modo=localStorage.getItem('inc-mm-modo')||'visor';}catch(e){}
 var bar=document.createElement('div');bar.className='vz-bar';
 bar.innerHTML='<button type="button" class="vz-p" aria-label="Pieza anterior">‹</button><span class="vz-n" aria-live="polite"></span><button type="button" class="vz-s" aria-label="Pieza siguiente">›</button><button type="button" class="vz-m"></button><span class="vz-pr" aria-hidden="true"><i></i></span>';
 box.parentNode.insertBefore(bar,box);
 var vis=function(){return [].filter.call(box.querySelectorAll('.item'),function(z){return !z.hidden;});},act=0;
 var cuenta=function(reset){var L=vis();if(reset){act=0;box.scrollLeft=0;}
  if(box.classList.contains('visor')){var w=box.clientWidth||1;act=Math.max(0,Math.min(L.length-1,Math.round(box.scrollLeft/w)));}
  bar.querySelector('.vz-n').textContent=box.classList.contains('visor')?(act+1)+' / '+L.length:L.length+' piezas';
  bar.querySelector('.vz-pr i').style.width=(L.length?(act+1)/L.length*100:0)+'%';};
 var pon=function(m){modo=m;box.classList.toggle('visor',m==='visor');bar.classList.toggle('lista',m!=='visor');bar.querySelector('.vz-m').textContent=m==='visor'?'Ver en lista':'Ver una a una';try{localStorage.setItem('inc-mm-modo',m);}catch(e){}cuenta(true);};
 var ve=function(k){var L=vis();k=Math.max(0,Math.min(L.length-1,k));if(L[k])box.scrollTo({left:L[k].offsetLeft-box.offsetLeft,behavior:'smooth'});};
 bar.querySelector('.vz-p').addEventListener('click',function(){ve(act-1);});bar.querySelector('.vz-s').addEventListener('click',function(){ve(act+1);});
 bar.querySelector('.vz-m').addEventListener('click',function(){pon(modo==='visor'?'lista':'visor');bar.scrollIntoView(true);});
 var tm;box.addEventListener('scroll',function(){clearTimeout(tm);tm=setTimeout(function(){cuenta();},60);},{passive:true});
 // los enlaces a una pieza (#mm-N: tira de miniaturas, fichas, especiales) la abren en el visor
 var irA=function(h){var el=h&&document.getElementById(h.slice(1));if(el&&el.classList.contains('item')&&box.classList.contains('visor')){bar.scrollIntoView(true);box.scrollLeft=el.offsetLeft-box.offsetLeft;cuenta();return true;}};
 document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#mm-"]');if(a&&irA(a.getAttribute('href'))){e.preventDefault();}});
 window.mmVisor={cuenta:cuenta};pon(modo);if(/^#mm-\d+$/.test(location.hash))setTimeout(function(){irA(location.hash);},300);}
function k0Medio(cat,n){var m=medioPor(cat,n);return m&&fold(m.n)===fold(n)?m:null;}
function medioPor(cat,n){n=(n||'').replace(/\s*(?:#|n\.?º\s*|núm\.?\s*)[\d.,]+\s*$/i,'');var f=fold(n);if(!f)return null;var ex=function(f){return cat.medios.find(function(m){return fold(m.n)===f;});};
 // «Suplemento (Medio)»: cuenta como el medio del paréntesis si no hay un medio con el nombre entero («La Razón (México)»)
 var pa=n.match(/\(([^()]+)\)\s*$/);
 return ex(f)||(pa&&ex(fold(pa[1])))||cat.medios.find(function(m){var g=fold(m.n);return g.length>3&&(f.indexOf(g)===0||g.indexOf(f)===0);})||null;}
// Título con la palabra destacada en magenta: *palabra* manda; si no, una palabra en mayúsculas o la más larga
function destaca(t){
 if(/\*[^*]+\*/.test(t))return esc(t).replace(/\*([^*]+)\*/,'<em>$1</em>').replace(/\*/g,'');
 var ws=t.split(/(\s+)/),best=-1,bl=0;
 ws.forEach(function(w,i){var c=w.replace(/[«»"“”.,:;!?¿¡()]/g,'');if(c.length>=4&&c===c.toUpperCase()&&/[A-ZÁÉÍÓÚÑ]/.test(c)&&!/^[IVXLCDM]+$/.test(c)&&best<0)best=i;});
 if(best<0)ws.forEach(function(w,i){var c=w.replace(/[«»"“”.,:;!?¿¡()]/g,'');if(c.length>bl&&c.length>=5&&STOP.indexOf(' '+c.toLowerCase()+' ')<0&&!/^[A-ZÁÉÍÓÚÑ]/.test(c)){bl=c.length;best=i;}});
 return ws.map(function(w,i){if(i!==best)return esc(w);var m=w.match(/^([«"“(¿¡]*)(.*?)([»"”.,:;!?)]*)$/);return esc(m[1])+'<em>'+esc(m[2])+'</em>'+esc(m[3]);}).join('');
}
function quita(t){return String(t||'').replace(/\*/g,'');}
function rango(d){var b=new Date(d+'T12:00:00');b=new Date(b.getTime()-b.getDay()*864e5);var a=new Date(b.getTime()-6*864e5); // la semana acaba el domingo anterior o igual a la fecha
 return a.getMonth()===b.getMonth()?a.getDate()+'–'+b.getDate()+' '+MES3[b.getMonth()]+' '+b.getFullYear():a.getDate()+' '+MES3[a.getMonth()]+'–'+b.getDate()+' '+MES3[b.getMonth()]+' '+b.getFullYear();}
function anioDe(mes,d){var i=MESES.indexOf(String(mes).toLowerCase());var y=+d.slice(0,4);return (i>=0&&i+1>+d.slice(5,7))?y-1:y;}
function tipoDe(t,def){t=t.toLowerCase();
 if(/portad/.test(t))return 'port';if(/\bmapas?\b|cartogr|\brutas?\b|\bdónde\b|territori/.test(t))return 'carto';
 if(/ilustra|dibuj|viñeta|cómic/.test(t))return 'ilus';if(/gráfic|datos|evoluci|cifras|aumento|subida|precios|encuesta|ranking/.test(t))return 'graf';
 if(/fotogra/.test(t))return 'foto';return def||'info';}
// tipo indicado a mano en la pieza: «Tipo: cartografía»
function tipoExpl(t){var m=String(t||'').match(/\bTipo\s*:\s*([^|\n;]+)/i);if(!m)return '';var w=m[1].toLowerCase().trim();
 var L=[['info',/^infograf/],['carto',/^cartograf|^mapa/],['graf',/^gr[aá]fic/],['port',/^portad/],['ilus',/^ilustraci/],['foto',/^fotograf/],['video',/^v[ií]deo/],['publi',/^publicidad/],['online',/^(online|interactiv)/]];
 for(var i=0;i<L.length;i++)if(L[i][1].test(w))return L[i][0];return '';}
// subrayador blanco: <palabras> en el texto de los posts nuevos
function subraya(root){var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),L=[],x;while((x=w.nextNode())){if(/<[^<>\s][^<>]{0,118}>/.test(x.nodeValue)&&!x.parentNode.closest('a,code,pre,.fuente'))L.push(x);}
 L.forEach(function(n){var f=document.createDocumentFragment(),t=n.nodeValue,re=/<([^<>\s][^<>]{0,118})>/g,i=0,m;
  while((m=re.exec(t))){if(m.index>i)f.appendChild(document.createTextNode(t.slice(i,m.index)));var k=document.createElement('mark');k.className='subr';k.textContent=m[1];f.appendChild(k);i=m.index+m[0].length;}
  if(i<t.length)f.appendChild(document.createTextNode(t.slice(i)));n.parentNode.replaceChild(f,n);});}
function bloque(el){return el.closest('.npf_row')||(el.closest('p')&&el.closest('.body')!==el.closest('p')?el.closest('p'):null)||el.closest('figure')||el;}
function textoDe(el){var t=document.createElement('div');t.innerHTML=el.innerHTML.replace(/<br\s*\/?>/gi,' | ');return t.textContent.replace(/ /g,' ');}
function nuevoTop(cls){var main=document.querySelector('main.wrap'),top=document.createElement('div');top.className=cls;main.parentNode.insertBefore(top,main);return {main:main,top:top};}
var LEG='<div class="legacy" role="note"><span class="lg-i" aria-hidden="true">»</span><p><b>Post del archivo.</b> Se publicó originalmente en una versión anterior de inconsolata» y puede que algún elemento no se vea como debería. <a href="mailto:inconsolataweb@gmail.com?subject=Algo%20roto%20en%20un%20post">¿Ves algo roto? Avísame »</a></p></div>';
function idMenor(a,b){return a.length<b.length||(a.length===b.length&&a<b);}
// el mucho más (o EXTRA!) anterior o siguiente: por la sección de cada post en los datos; los títulos puestos a mano no cubren todos los posts
function vecino(id,re,antes,sc){var r=null,sec=sc||(/EXTRA/i.test(re.source)?'x':'m'),M=(typeof META0!=='undefined'&&META0)||{};
 Object.keys(M).concat(Object.keys(TIT)).forEach(function(k){if(!((M[k]&&M[k][0]===sec)||(!M[k]&&TIT[k]&&re.test(TIT[k]))))return;
 if(antes?idMenor(k,id)&&(!r||idMenor(r,k)):idMenor(id,k)&&(!r||idMenor(k,r)))r=k;});return r;}
function finRow(art){var sh=art.querySelector('.share'),sp=art.querySelector('.support');
 return '<div class="endrow"><div style="display:flex;flex-direction:column;gap:10px"><span class="caps">Compartir</span>'+(sh?sh.outerHTML:'')+'</div>'+(sp?sp.outerHTML:'')+'</div>';}


// ---------- «retahíla» final de enlaces a entregas anteriores de una serie → bloque de botones como el del EXTRA!
function esPost(a){return /inconsolata\.com\/post\/|^\/post\/|tumblr\.com\/post\//.test(a.getAttribute('href')||'');}
function serieDe(b,id){
 var ps=[].filter.call(b.querySelectorAll('p,div'),function(p){return !p.querySelector('img')&&[].filter.call(p.querySelectorAll('a[href]'),esPost).length>=3&&!p.closest('.fuente');});
 var p=ps[ps.length-1];if(!p)return null;
 var ls=[],h=p.innerHTML.replace(/<a\b[^>]*href="([^"]*)"[^>]*>([\s\S]*?)<\/a>/gi,function(m0,hr,tx){var d=document.createElement('div');d.innerHTML=tx;ls.push({h:hr.replace(/&amp;/g,'&'),t:d.textContent.replace(/\s+/g,' ').trim()});return '\u0001'+(ls.length-1)+'\u0002';});
 h=h.replace(/<br\s*\/?>/gi,'|');var d0=document.createElement('div');d0.innerHTML=h;var tx=d0.textContent.replace(/ /g,' ');
 var label='',rows=[{y:'',ls:[]}],antes=true,nr=function(){if(rows[rows.length-1].ls.length||rows[rows.length-1].y)rows.push({y:'',ls:[]});};
 tx.split(/(\u0001\d+\u0002)/).forEach(function(tk){
  var mm=tk.match(/^\u0001(\d+)\u0002$/);
  if(mm){var l=ls[+mm[1]];if(l&&l.t&&esPost({getAttribute:function(){return l.h;}})){l.cur=!!(id&&l.h.indexOf('/post/'+id)>=0);rows[rows.length-1].ls.push(l);antes=false;}return;}
  tk.split('|').forEach(function(seg,k){
   if(k>0)nr();
   var re=/(\d{4})\s*:/g,m,last=0,pre='';
   while((m=re.exec(seg))){if(antes&&!pre)pre=seg.slice(0,m.index);nr();rows[rows.length-1].y=m[1];last=re.lastIndex;}
   if(antes)label+=' '+(pre||(last?'':seg));
  });
 });
 rows=rows.filter(function(r){return r.ls.length;});
 if(!rows.length)return null;
 label=label.replace(/[…\.]+/g,' ').replace(/\s+de\s*$/,'').replace(/[:·\s]+$/,'').replace(/^\s*[»·\s]+/,'').trim()||'Entregas anteriores';
 // quita también un separador «…» suelto justo antes
 var pr=p.previousElementSibling;if(pr&&pr.tagName==='P'&&/^[\s…\.]*$/.test(pr.textContent)&&!pr.querySelector('img'))pr.remove();
 p.remove();
 return {label:label,rows:rows};
}
function serieHTML(sr){
 return '<section class="serie"><div class="caps">'+esc(sr.label)+' »</div>'+sr.rows.map(function(r){return '<div class="prev-row'+(r.y?' y':'')+'">'+(r.y?'<span class="yr">'+r.y+'</span>':'')+
  '<span class="ls">'+r.ls.map(function(l){return '<a href="'+esc(l.h)+'"'+(l.cur?' class="cur"':'')+'>'+esc(l.t)+'</a>';}).join('')+'</span></div>';}).join('')+'</section>';
}

// ---------- galería de portadas para la retahíla de una serie anual (activada por post en ajustes: «galeria»)
// {"galeria": {"titulo": "Personaje del año", "de": "Time", "actual": "Dario Amodei"}}: cada enlace «Nombre (año)» pasa a ser su portada,
// con la del propio post delante, más grande. Las portadas salen de la imagen principal de cada post (archivo).
function galeriaHTML(sr,id,G,d){
 var it=[];sr.rows.forEach(function(r){r.ls.forEach(function(l){var m=l.t.match(/^(.*?)\s*\((\d{4})\)\s*$/),k=(l.h.match(/\/post\/(\d+)/)||[])[1];
  it.push({n:m?m[1]:l.t,y:m?m[2]:r.y,h:l.h.replace(/^https?:\/\/(www\.)?inconsolata\.com/,''),k:k});});});
 var ya=it.some(function(x){return x.k===id;});
 if(!ya&&G.actual)it.push({n:G.actual,y:String(G.año||(d||'').slice(0,4)),h:'#',k:id,cur:true});
 it.forEach(function(x){if(x.k===id)x.cur=true;});
 it.sort(function(a,b){return (b.cur?1:0)-(a.cur?1:0)||(+b.y)-(+a.y);});
 var cuenta={};it.forEach(function(x){var q=x.n.toLowerCase();cuenta[q]=(cuenta[q]||[]).concat(x.y);});
 var ys=it.map(function(x){return +x.y;}).filter(Boolean),y0=Math.min.apply(null,ys),y1=Math.max.apply(null,ys);
 var card=function(x,i){var otra=(cuenta[x.n.toLowerCase()]||[]).filter(function(y){return y!==x.y;});
  return '<li class="gp-it'+(x.cur?' cur':'')+'" style="--i:'+i+'"><a href="'+esc(x.h)+'"'+(x.cur?' aria-current="page"':'')+' data-k="'+esc(x.k||'')+'">'+
   '<span class="gp-c"></span>'+
   (x.cur?'<span class="gp-este caps">Este año »</span>':'')+
   '<span class="gp-y soft">'+esc(x.y)+'</span><span class="gp-n">'+esc(x.n)+'</span>'+
   (otra.length?'<span class="gp-otra caps">También en '+otra.sort().join(' y ')+'</span>':'')+'</a></li>';};
 return '<section class="gal-poy" aria-label="'+esc((G.titulo||sr.label)+(G.de?' de '+G.de:''))+'"><header class="gp-hd">'+
  '<span class="gp-k caps">'+esc(sr.label)+' »</span><h2 class="soft">'+esc(G.titulo||sr.label)+(G.de?' <i>de '+esc(G.de)+'</i>':'')+'</h2>'+
  '<span class="gp-r caps">'+y0+' – '+y1+' · '+it.length+' portadas</span></header><ol class="gp-grid">'+it.map(card).join('')+'</ol></section>';
}
function galeriaPortadas(el,id){
 var cur=el.querySelector('.gp-it.cur .gp-c'),mi=document.querySelector('.visual img');
 get('archivo').then(function(A){var P={};A.posts.forEach(function(p){P[p.i]=p;});
  [].forEach.call(el.querySelectorAll('.gp-it a'),function(a){var p=P[a.dataset.k],src=p&&p.im;if(!src&&a.dataset.k===id&&mi)src=mi.src;if(!src)return;
   var c=a.querySelector('.gp-c');if(c.querySelector('img'))return;c.insertAdjacentHTML('beforeend','<img loading="lazy" src="'+esc(src)+'" alt="Portada de '+esc(a.querySelector('.gp-n').textContent)+' ('+esc(a.querySelector('.gp-y').textContent)+')" onerror="this.remove()">');});
 }).catch(function(){});
 if(cur&&mi)cur.insertAdjacentHTML('beforeend','<img src="'+esc(mi.src)+'" alt="Portada de '+esc((el.querySelector('.gp-it.cur .gp-n')||{}).textContent||'')+'">');
 if(window.IntersectionObserver&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)){el.classList.add('gp-anim');
  var io=new IntersectionObserver(function(z){z.forEach(function(e){if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
  [].forEach.call(el.querySelectorAll('.gp-it'),function(li){io.observe(li);});}
}

// ---------- mucho más
function vMM(o){
 document.body.classList.add('v-mm');
 var b=o.body,id=o.id,d=o.d,cat=o.cat,ims=o.ims,n=ims.length;
 var num=((TIT[id]||'')+' '+b.textContent).replace(/ /g,' ').match(/semana\s+([IVXLCDM]+)(?![A-Za-zÁÉÍÓÚáéíóúÑñ])/);num=num?num[1].toUpperCase():'';
 // sin número en el título: el «mucho más» sale cada domingo desde el 30 de octubre de 2011, así que se cuenta por semanas
 if(!num&&d){var sem=Math.round((new Date(d+'T12:00:00')-new Date('2011-10-30T12:00:00'))/(7*864e5));if(sem>0)num=romano(sem);}
 var p1=[].find.call(b.querySelectorAll('p'),function(p){var t=p.textContent.trim();return t.length>60&&!/Trabajo\s*:/.test(t)&&!/^[…\.]+$/.test(t);});
 var intro=p1?p1.textContent.replace(/ /g,' ').trim().replace(/\s*[^.!?]*(tras el salto|salto de rigor)[^.!?]*[.!?:]?\s*$/i,'').trim():'';
 var def=o.tipos.length===1?o.tipos[0]:'info';
 var it=ims.map(function(im,i){
  var r={im:im,tr:'',au:[],md:'',fe:'',mo:null};
  if(im.el){var bl=bloque(im.el),nx=bl.nextElementSibling,k=0;
   // el pie es el siguiente párrafo con texto (saltando separadores de puntos y vacíos)
   while(nx&&k<4&&(nx.tagName!=='P'||!nx.textContent.replace(/[\s…\.\u00a0]/g,''))&&!nx.querySelector('img')){nx=nx.nextElementSibling;k++;}
   if(nx&&nx.tagName==='P'&&!nx.querySelector('img')&&nx.textContent.replace(/[\s…\.\u00a0]/g,'')){
    var tx=textoDe(nx),bb=nx.querySelector('b,strong');
    if(/Trabajo\s*:|Medio\s*:/.test(tx)){
     // delante de «Trabajo:» pueden ir, sin nombre, el tipo y las etiquetas de la pieza: «cartografía | elecciones 29-N | Trabajo: …»
     var sinN=0,antes=true;
     tx.split('|').forEach(function(f){var m=f.match(/^\s*(Trabajo|Autor(?:a|es|as)?|Medio|Tipo)\s*:\s*(.*)$/i);
      if(!m){var v=f.trim();if(antes&&v&&v.indexOf(':')<0){if(sinN===0&&!r.tp)r.tp=tipoExpl('Tipo: '+v);else if(sinN===1)r.etq=v.split(',').map(function(e){return e.trim();}).filter(Boolean);sinN++;}return;}
      if(/^Trabajo/i.test(m[1]))antes=false;
      if(/^Tipo/i.test(m[1])){r.tp=tipoExpl('Tipo: '+m[2]);return;}
      if(/^Trabajo/i.test(m[1]))r.tr=m[2].trim().replace(/\.$/,'');
      else if(/^Autor/i.test(m[1]))r.au=m[2].split(/\s+y\s+|,\s*/).map(function(a){return a.trim().replace(/\.$/,'');}).filter(Boolean);
      else{r.md=(bb?bb.textContent:m[2].split(',')[0]).trim();}});
    } else {
     // formato antiguo: una frase libre con el medio en negrita
     r.md=bb?bb.textContent.trim():'';var t0=tx.trim();
     var c0=t0.match(/^(.{8,140}?),\s+(el|del|durante|en)\s/);
     if(c0&&t0.length<220)r.tr=c0[1];else r.desc=nx.innerHTML;
    }
    // varios días del mismo mes («del 6 y 7 de diciembre»): se muestran todos
    var fm=tx.match(/(\d{1,2}(?:\s*(?:,|y|e)\s*\d{1,2})*)\s+de\s+([a-záéíóú]+)/i);if(fm&&MESES.indexOf(fm[2].toLowerCase())>=0)r.fe=fm[1].replace(/\s*,\s*/g,', ').replace(/\s+(y|e)\s+/g,' $1 ')+' de '+fm[2].toLowerCase();
   }}
  r.mo=medioPor(cat,r.md);r.tipo=r.tp||tipoDe(r.tr||r.desc||'',def);r.es=espDeEtq(r.etq);return r;});
 var lb=it.map(function(r,i){return {src:r.im.src,cap:(r.md?(r.mo?r.mo.n:r.md)+' · ':'')+(r.tr||'imagen '+(i+1))+' · '+(i+1)+' de '+n};});
 var cover=n?[it[0],it[Math.floor(n/3)],it[n-1]].filter(function(x,i,a){return a.indexOf(x)===i;}):[];
 var hero='<section class="mm-hero"><div class="wrap inner"><div class="txt"><span class="caps" style="font-size:15px;letter-spacing:3px">La semana en infografías · '+rango(d)+'</span>'+
  '<h1 class="soft">mucho más »</h1><span class="num">semana '+num+'</span>'+(intro?'<p>'+esc(intro)+'</p>':'')+'</div>'+
  '<div class="cover-fan" aria-hidden="true">'+cover.map(function(r){return '<div class="cf"><img src="'+esc(r.im.el?srcDe(r.im.el,700):r.im.src)+'" alt="" onerror="this.remove()"></div>';}).join('')+'</div></div></section>';
 var th='<nav class="index" aria-label="Las '+n+' infografías de la semana"><div class="perf"></div><div class="thumbs" style="grid-template-columns:repeat('+Math.max(n,8)+',minmax(0,1fr))">'+
  it.map(function(r,i){return '<a href="#mm-'+(i+1)+'"><div class="t"><img loading="lazy" src="'+esc(r.im.el?srcDe(r.im.el,250):r.im.src)+'" alt="" onerror="this.remove()"></div><span>'+esc(r.mo?r.mo.n:(r.md||('nº '+(i+1))))+'</span></a>';}).join('')+'</div><div class="perf"></div></nav>';
 var items=it.map(function(r,i){
  var al=(TN[r.tipo]||'Imagen')+(r.md?' de '+(r.mo?r.mo.n:r.md):'')+(r.tr?': '+r.tr:'');
  var y=r.fe?anioDe(r.fe.split(' de ')[1],d):'';
  return '<article class="item'+(i%2?' alt':'')+'" id="mm-'+(i+1)+'" data-tipo="'+r.tipo+'" data-etq="'+esc((r.etq||[]).map(fold).join('|'))+'"><button type="button" class="img" data-lb="'+i+'" aria-label="Ampliar: '+esc(r.tr||('imagen '+(i+1)))+'"><span class="tape" aria-hidden="true"></span><img loading="lazy" src="'+esc(r.im.el?srcDe(r.im.el,1280):r.im.src)+'" alt="'+esc(al)+'" onerror="this.remove()"><span class="zoom">Ampliar »</span></button>'+
   '<div class="txt">'+(r.es?'<a class="ico-esp" href="/especiales#'+esc(r.es)+'"><svg class="ico" viewBox="0 0 64 64" role="img" aria-label="Especial: '+esc(espNom(r.es))+'" style="overflow:visible"><title>Especial: '+esc(espNom(r.es))+'</title><use href="#'+espSym(r.es)+'" class="k"/><use href="#'+espSym(r.es)+'" class="m" x="3" y="2.5"/></svg></a>':ico(r.tipo,'ico'))+(r.md?'<span class="md-l">'+(r.mo&&r.mo.ficha?'<a href="'+fichaMedio(r.mo)+'" class="medio">':'<span class="medio">')+(r.mo&&r.mo.av?'<span class="av" aria-hidden="true"><img src="'+r.mo.av+'" alt=""></span>':'')+esc(r.mo?r.mo.n:r.md)+(r.mo&&r.mo.ficha?'</a>':'</span>')+(r.mo&&fold(r.md)!==fold(r.mo.n)&&/\(.+\)|#\s*\d|n\.?º\s*\d/i.test(r.md)?'<span class="supl">'+esc(r.md)+'</span>':'')+'</span>':'')+
   (r.tr?'<h2>'+esc(r.tr)+'</h2>':'')+(r.desc?'<p class="desc">'+r.desc+'</p>':'')+(r.au.length?'<span class="by">por '+r.au.map(function(a){return '<a href="'+fichaAutor(a)+'">'+esc(a)+'</a>';}).reduce(function(o,a,i,L){return o+(i===0?'':i===L.length-1?' y ':', ')+a;},'')+'</span>':'')+
   (r.fe?'<span class="when">'+esc(r.fe)+' de '+y+'</span>':'')+'</div></article>';}).join('');
 var cu={todas:n};it.forEach(function(r){cu[r.tipo]=(cu[r.tipo]||0)+1;});
 var prev=vecino(id,/^Mucho más/i,true),nextw=vecino(id,/^Mucho más/i,false);
 var deRom=function(r){var v={I:1,V:5,X:10,L:50,C:100,D:500,M:1000},n=0;r=(r||'').toUpperCase();for(var i=0;i<r.length;i++){var a=v[r[i]]||0,b=v[r[i+1]]||0;n+=a<b?-a:a;}return n;};
 var pn=function(k,lab){if(!k)return '';var t=((TIT[k]||'').match(/semana\s+([IVXLCDM]+)(?![A-Za-zÁÉÍÓÚáéíóúÑñ])/)||[])[1]||'';
  if(!t&&num){var nn=deRom(num)+(/anterior/.test(lab)?-1:1);if(nn>0)t=romano(nn);}return '<a href="/post/'+k+'" class="pn"><span class="caps">'+lab+'</span><span class="big soft">'+t+'</span></a>';};
 var x=nuevoTop('mm-top');
 // cinta en movimiento: tipos de pieza, temas del post y etiquetas de las piezas (los tipos y las etiquetas filtran; los temas llevan a su página)
 var CT=(typeof cat0!=='undefined'&&cat0)||o.cat,mtT=((typeof META0!=='undefined'&&META0[id])||[])[4]||[],temasP=mtT.map(function(i){return CT.temas[i];}).filter(function(t){return t&&t.x!=='oculto';});
 // especiales: los de las piezas (por sus etiquetas) y los temas-especial del post, delante del resto de temas
 var eS=[];it.forEach(function(r){if(r.es&&eS.indexOf(r.es)<0)eS.push(r.es);});
 temasP.forEach(function(t){if(t.x==='sub'&&t.e&&eS.indexOf(t.e)<0)eS.push(t.e);});
 var tN=temasP.filter(function(t){return !(t.x==='sub'&&t.e);});
 var cE=function(sl){var c=it.filter(function(r){return r.es===sl;}).length;return '<a class="tk-t tk-e" href="/especiales#'+esc(sl)+'"><svg viewBox="0 0 64 64" aria-hidden="true"><use href="#'+espSym(sl)+'"/></svg>'+esc(espNom(sl))+(c?' <small>('+c+')</small>':'')+'</a>';};
 var chips='<span class="caps tk-l">Ver »</span>'+['todas','info','carto','graf','ilus','port','foto','video','online'].filter(function(t){return cu[t];}).map(function(t){return '<button type="button" data-f="t:'+t+'" aria-pressed="'+(t==='todas')+'">'+(t==='todas'?'Todas':ico(t)+esc(TN[t]))+' ('+cu[t]+')</button>';}).join('')+
  (eS.length||tN.length?'<span class="caps tk-l">Temas »</span>'+eS.map(cE).join('')+tN.map(function(t){var ti=CT.temas.indexOf(t);return '<a class="tk-t" href="/buscador#h='+ti+'"><svg viewBox="0 0 64 64" aria-hidden="true"><use href="#'+TS[ti]+'"/></svg>'+esc(t.n)+'</a>';}).join(''):'');
 x.top.innerHTML=(d<LANZAMIENTO?'<div class="wrap">'+LEG+'</div>':'')+hero+(n?th:'')+(n>1?'<div class="filters tk"><div class="tk-v" id="filters"><div class="tk-r">'+chips+'</div></div></div>':'');
 x.main.innerHTML='<div id="items">'+items+'</div><section class="close">'+pn(prev,'« Semana anterior')+pn(nextw,'Semana siguiente »')+(o.art.querySelector('.support')?o.art.querySelector('.support').outerHTML:'')+'</section>';
 var fw=document.getElementById('filters');
 if(fw){var tr=fw.querySelector('.tk-r');
  // si no cabe, la cinta se duplica y avanza sola (se para al pasar el ratón o al usar el teclado; quieta si se pide menos movimiento)
  var gira=function(){var c=fw.querySelector('.tk-c');if(c)c.remove();fw.classList.remove('gira');
   if(matchMedia('(prefers-reduced-motion: reduce)').matches||tr.scrollWidth<=fw.parentNode.clientWidth)return;
   c=tr.cloneNode(true);c.className='tk-r tk-c';c.setAttribute('aria-hidden','true');[].forEach.call(c.querySelectorAll('a,button'),function(z){z.tabIndex=-1;});fw.appendChild(c);
   fw.style.setProperty('--tk',Math.max(25,tr.scrollWidth/45)+'s');fw.classList.add('gira');};
  setTimeout(gira,50);var gt;addEventListener('resize',function(){clearTimeout(gt);gt=setTimeout(gira,200);});
  fw.addEventListener('click',function(e){var b=e.target.closest('button[data-f]');if(!b)return;var f=b.dataset.f;
   [].forEach.call(fw.querySelectorAll('button[data-f]'),function(z){z.setAttribute('aria-pressed',String(z.dataset.f===f));});
   var t=f.slice(2);[].forEach.call(document.querySelectorAll('.item'),function(z){z.hidden=f==='t:todas'?false:f.charAt(0)==='t'?z.dataset.tipo!==t:('|'+z.dataset.etq+'|').indexOf('|'+t+'|')<0;});
   if(window.mmVisor)mmVisor.cuenta(true);});}
 if(document.documentElement.classList.contains('lite'))visorMM(n);
 document.title='mucho más » semana '+num+' · inconsolata»';
 return lb;
}

// EXTRA!: filas justificadas. Cada fila reparte su ancho entre sus páginas en proporción a su forma, con la misma altura para todas, así que no
// quedan huecos y los tamaños varían solos (las apaisadas salen anchas, las verticales estrechas). La altura objetivo alterna entre filas
// altas y bajas para dar ritmo, y la primera fila es la más alta.
function bentoX(){var g=document.querySelector('.v-x .bento');if(!g)return;var W=g.clientWidth-2-g.querySelectorAll('.fr').length*0.5,mov=W<700,gap=parseFloat(getComputedStyle(g).columnGap)||22,P=16;
 var T=mov?[300,210]:[560,380,460,340],fs=[].slice.call(g.querySelectorAll('.fr')),R=function(f){return +f.dataset.r||.75;},filas=[],row=[];
 fs.forEach(function(f){row.push(f);var sr=row.reduce(function(a,x){return a+R(x);},0),tg=T[filas.length%T.length];
  if(sr*tg+gap*(row.length-1)+P*row.length>=W||(mov&&row.length===2)){filas.push(row);row=[];}});
 // una página suelta al final se suma a la fila anterior, para no dejar una huérfana a medio ancho
 if(row.length===1&&filas.length&&!mov)filas[filas.length-1]=filas[filas.length-1].concat(row);else if(row.length)filas.push(row);
 filas.forEach(function(row,t){var sr=row.reduce(function(a,f){return a+R(f);},0),h=(W-gap*(row.length-1)-P*row.length)/sr,tg=T[t%T.length];
  if(t===filas.length-1&&h>tg*1.25)h=tg*1.25;
  row.forEach(function(f){var r=R(f),w=Math.floor(r*h);f.style.width=(w+P)+'px';var im=f.querySelector('img');if(im){im.style.height=Math.floor(h)+'px';im.style.width=w+'px';}});});}
// ---------- EXTRA!
function vX(o){
 document.body.classList.add('v-x');
 var b=o.body,id=o.id,d=o.d,cat=o.cat,ims=o.ims,n=ims.length;
 var nn=((TIT[id]||'').match(/(\d+)/)||(o.art.dataset.perm||'').match(/extra-?(\d+)/i)||[]);nn=nn[1]||'';
 var txt=b.textContent.replace(/ /g,' ');
 var pm=[].find.call(b.querySelectorAll('p'),function(p){return /destacamos|recopilaci|selecci[oó]n/i.test(p.textContent)&&!/EXTRA! es una secci/i.test(p.textContent);});
 var mm0=((pm?pm.textContent:txt)+' ').toLowerCase().match(new RegExp('\\b('+MESES.join('|')+')\\b'));var mes=mm0?mm0[1]:'';
 var pin=[].find.call(b.querySelectorAll('p'),function(p){return /EXTRA! es una secci/i.test(p.textContent);});
 var intro=pin?pin.textContent.trim():'EXTRA! es una sección mensual que recopila los mejores diseños en las páginas de la prensa nacional e internacional.';
 if(mes)intro=intro.replace(/\s*$/,'')+' Esta es la selección de '+mes+'.';
 var items=[];
 var sec=0;[].forEach.call(b.querySelectorAll('li'),function(li0){
  // última línea de datos («infografía | historia | Autor: … | El Correo, del 13 de septiembre»): fuera del texto, solo para el pie, la ficha y el índice
  var li=li0.cloneNode(true),pr=li.innerHTML.split(/<br\s*\/?>/i),dat=null;
  if(pr.length>1&&pr[pr.length-1].indexOf('|')>=0){var F=pr.pop().split('|').map(function(f){return f.replace(/<[^>]+>/g,'').replace(/&nbsp;/g,' ').trim();});li.innerHTML=pr.join('<br>');
   dat={tp:'',md:'',fe:'',au:''};F.forEach(function(f,k){var mf=f.match(/^(.*?),?\s+del?\s+(\d{1,2}\s+de\s+[a-záéíóú]+(?:\s+de\s+\d{4})?)\s*$/i);
    if(mf){dat.md=mf[1].trim();dat.fe=mf[2].toLowerCase();}else if(/^Autor(a|es|as)?\s*:/i.test(f))dat.au=f.replace(/^[^:]*:\s*/,'');else if(k===0)dat.tp=tipoExpl('Tipo: '+f);});
   if(!dat.md){var ul=F[F.length-1];if(ul&&!/:/.test(ul)&&k0Medio(cat,ul))dat.md=ul;}}
  var m=li.textContent.match(/^\s*\[(\d+)(?:\s*[-–]\s*(\d+))?\]/);
  if(!m){var ns=(li.textContent.match(/\((\d{1,2})\)/g)||[]).map(function(z){return +z.replace(/\D/g,'');});
   if(ns.length)m=[null,String(Math.min.apply(null,ns)),Math.max.apply(null,ns)>Math.min.apply(null,ns)?String(Math.max.apply(null,ns)):null];else{sec++;m=[null,String(sec),null];}}
  sec=+(m[2]||m[1]);
  var h=li.innerHTML.replace(/^\s*\[[^\]]*\]\s*/,'').replace(/\s*\|?\s*(<(i|em)>\s*)?Tipo(\s*<\/(i|em)>)?\s*:\s*[^|<]+/i,''),bb=li.querySelector('b,strong'),md=bb?bb.textContent.trim():'';
  // tipo y etiquetas sin nombre al principio («portada | elecciones 29-N | <b>El País</b>…»): fuera del texto visible
  var tpL='',pz=h.split('|');if(pz.length>1){var k0=0;while(k0<2&&k0<pz.length-1&&!/<(b|strong)\b|:/.test(pz[k0])&&pz[k0].replace(/<[^>]+>/g,'').trim().length<120){if(k0===0)tpL=tipoExpl('Tipo: '+pz[0].replace(/<[^>]+>/g,''));k0++;}if(k0)h=pz.slice(k0).join('|').replace(/^\s+/,'');}
  var fes=li.textContent.match(/\d{1,2}\s+de\s+[a-záéíóú]+/gi)||[],fe=(fes.length?fes[fes.length-1].match(/(\d{1,2})\s+de\s+([a-záéíóú]+)/i):[]);var fd=(li.textContent.match(/d[ií]a\s+(\d{1,2})/i)||[])[1];
  if(dat){if(dat.md){md=dat.md;}if(dat.fe)fe=[null].concat(dat.fe.match(/(\d{1,2})\s+de\s+([a-záéíóú]+)/i).slice(1));if(dat.tp)tpL=dat.tp;}
  items.push({au:dat?dat.au:'',t:li.textContent.replace(/^\s*\[[^\]]*\]\s*/,'').trim(),a:+m[1],z:+(m[2]||m[1]),lab:'['+m[1]+(m[2]?'–'+m[2]:'')+']',bs:[].map.call(li.querySelectorAll('b,strong'),function(z){return z.textContent.trim();}),h:h,md:md,mo:medioPor(cat,md),fe:fe[1]&&MESES.indexOf(fe[2].toLowerCase())>=0?fe[1]+' de '+fe[2].toLowerCase():(fd&&mes?fd+' de '+mes:''),tipo:tpL||tipoExpl(li.textContent)||tipoDe(li.textContent,'info')});});
 var deI=function(i){return items.find(function(x){return i+1>=x.a&&i+1<=x.z;});};
 var lb=ims.map(function(im,i){var x=deI(i);return {src:im.src,txt:x?x.t:'',cap:(x?x.lab+' '+(x.mo?x.mo.n:x.md)+' · ':'')+'imagen '+(i+1)+' de '+n};});
 var fr=ims.map(function(im,i){var x=deI(i),l=x?'<span style="color:var(--accent)">'+esc(x.lab)+'</span> '+esc(x.mo?x.mo.n:x.md):'imagen '+(i+1);
  var w=+(im.el&&im.el.getAttribute('data-orig-width'))||0,hh=+(im.el&&im.el.getAttribute('data-orig-height'))||0,r=w&&hh?w/hh:0.75;
  return '<button type="button" class="fr" data-lb="'+i+'" data-r="'+r.toFixed(3)+'" aria-label="Ampliar imagen '+(i+1)+'"><img loading="lazy" src="'+esc(im.el?srcDe(im.el,1280):im.src)+'" alt="'+esc(x?(x.mo?x.mo.n:x.md):'')+'" onerror="this.remove()"><span class="n">'+l+'</span></button>';}).join('');
 var idx=items.map(function(x){return '<li><span class="k-n'+(x.lab.length>4?' w':'')+'">'+esc(x.lab)+'</span><div><span class="md">'+(x.md?(x.mo&&x.mo.ficha?'<a href="'+fichaMedio(x.mo)+'" class="md-a">':'<span class="md-a">')+(x.mo&&x.mo.av?'<span class="av" aria-hidden="true"><img src="'+x.mo.av+'" alt=""></span>':'')+esc(x.mo?x.mo.n:x.md)+(x.mo&&x.mo.ficha?'</a>':'</span>'):'')+(x.fe?' · '+esc(x.fe):'')+(x.au?' · <span class="au">'+esc(x.au)+'</span>':'')+'</span>'+
  '<div class="tx">'+x.h+'</div></div>'+ico(x.tipo)+'</li>';}).join('');
 var meds={};items.forEach(function(x){x.bs.forEach(function(z){if(z)meds[fold(z)]=1;});});
 // EXTRA! anteriores: los enlaces del final del post
 var pa=[].find.call(b.querySelectorAll('p'),function(p){return /EXTRA! anteriores/i.test(p.textContent);}),r1='',r2='';
 if(pa&&/EXTRA! anteriores/i.test(pa.textContent)){[].forEach.call(pa.querySelectorAll('a'),function(a){var t=a.textContent.trim(),h=a.getAttribute('href')||'',k=(h.match(/extra(\d+)/)||[])[1];
  if(/^\d{4}$/.test(t))r2+='<a class="yr" href="'+esc(h)+'">'+t+'</a>';else r1+='<a href="'+esc(h)+'">'+(k?'nº '+k+' · ':'')+esc(t)+'</a>';});}
 var sx='',srx=(!r1&&!r2)?serieDe(b,id):null;
 if(srx){var sx=srx.rows.map(function(r){return '<div class="prev-row'+(r.y?' y':'')+'">'+(r.y?'<span class="yr">'+r.y+'</span>':'')+'<span class="ls">'+r.ls.map(function(l){var k=(l.h.match(/extra-?(\d+)/i)||[])[1];return '<a href="'+esc(l.h)+'">'+(k?'nº '+k+' · ':'')+esc(l.t)+'</a>';}).join('')+'</span></div>';}).join('');}
 if(!r1){var c=id;for(var q=0;q<4;q++){c=vecino(c,/^EXTRA!/i,true);if(!c)break;r1+='<a href="/post/'+c+'">'+esc((TIT[c]||'').replace(/^EXTRA!\s*/i,'')||'nº anterior')+'</a>';}}
 var x=nuevoTop('mm-top');
 x.top.innerHTML=(d<LANZAMIENTO?'<div class="wrap">'+LEG+'</div>':'')+'<section class="xhero"><div class="wrap inner"><div class="l">'+
  '<div class="crumbs caps" style="padding:0"><a href="/" style="color:#fff">inconsolata</a><i style="color:var(--yellow)">»</i><a href="/tagged/EXTRA!" style="color:#fff">EXTRA!</a></div>'+
  '<h1 class="xw" aria-label="EXTRA! número '+nn+'"><span aria-hidden="true">E</span><span aria-hidden="true">x</span><span aria-hidden="true">t</span><span aria-hidden="true">r</span><span aria-hidden="true">a</span><span aria-hidden="true">!</span></h1></div>'+
  '<div class="r"><span class="xnum">nº '+nn+'</span><p>'+esc(intro)+'</p><div class="meta">'+(mes?'<span>'+mes[0].toUpperCase()+mes.slice(1)+' de '+anioDe(mes,d)+'</span>':'<span>'+fecha(d)+'</span>')+(items.length?'<span>'+n+' piezas</span><span>'+Object.keys(meds).length+' medios</span>':'<span>'+n+' imágenes</span>')+'</div></div></div></section>';
 x.main.innerHTML='<section class="gal"><div class="gal-head"><span class="caps">Las páginas · '+n+'</span><span style="font-size:13px;font-weight:600">Pulsa para ampliar »</span></div><div class="masonry bento">'+fr+'</div></section>'+
  (idx?'<section class="idx"><div class="caps" style="margin-bottom:14px">En este EXTRA! »</div><ol>'+idx+'</ol></section>':'')+
  (sx?'<section class="prev"><div class="caps" style="border-top:2px solid var(--ink);padding-top:12px">EXTRA! anteriores »</div><div class="prev-row"><a class="cur" href="#">nº '+nn+(mes?' · '+mes:'')+'</a></div>'+sx+'</section>':'')+(!sx&&(r1||r2)?'<section class="prev"><div class="caps" style="border-top:2px solid var(--ink);padding-top:12px">EXTRA! anteriores »</div><div class="prev-row"><a class="cur" href="#">nº '+nn+(mes?' · '+mes:'')+'</a>'+r1+'</div>'+(r2?'<div class="prev-row">'+r2+'</div>':'')+'</section>':'')+
  finRow(o.art);
 document.title='EXTRA! nº '+nn+' · inconsolata»';
 setTimeout(bentoX,0);var bt;addEventListener('resize',function(){clearTimeout(bt);bt=setTimeout(bentoX,150);});
 return lb;
}

// ---------- metablog (posts de texto largos)
function vB(o){
 document.body.classList.add('v-b');
 var art=o.art,b=o.body,d=o.d,t=o.t;
 var tags=(art.dataset.tags||'').split('|').map(function(x){return x.trim().toLowerCase();});
 var badges=['metablog','offtopic','detallitos'].filter(function(x){return tags.indexOf(x)>=0;});if(!badges.length&&SECN[o.s])badges=[SECN[o.s]];
 // limpieza del cuerpo
 [].forEach.call(b.querySelectorAll('h1'),function(h){h.remove();});
 o.ims.forEach(function(im){if(!im.el)b.insertAdjacentHTML('afterbegin','<figure><img src="'+esc(im.src)+'" alt=""></figure>');});
 [].forEach.call(b.querySelectorAll('p'),function(p){if(!p.textContent.trim()&&!p.querySelector('img,iframe,video'))p.remove();});
 var srb=serieDe(b,o.id);
 var words=b.textContent.trim().split(/\s+/).length,mins=Math.max(1,Math.round(words/200));
 var lb=[],k=0,hero='',col=document.createElement('div');col.className='col';
 var shot=function(im){var i=k++;lb.push({src:srcDe(im,99999),cap:t+' · imagen '+(i+1)});return '<button type="button" class="fshot" data-lb="'+i+'" aria-label="Ampliar imagen '+(i+1)+'"><img loading="lazy" src="'+esc(srcDe(im,1280))+'" alt="" onerror="this.remove()"></button>';};
 var lead=false,cap=false,alt=0,heads=[];
 [].slice.call(b.childNodes).forEach(function(nd){
  if(nd.nodeType!==1){if(nd.nodeType===3&&nd.textContent.trim())col.insertAdjacentHTML('beforeend','<p>'+esc(nd.textContent)+'</p>');return;}
  var tg=nd.tagName,imgs=[].slice.call(nd.querySelectorAll('img'));
  if((nd.classList.contains('npf_row')||tg==='FIGURE'||(tg==='P'&&imgs.length&&!nd.textContent.trim()))&&imgs.length){
   if(!hero&&!lead){hero='<figure class="hero-one">'+shot(imgs[0])+'</figure>';imgs=imgs.slice(1);if(!imgs.length)return;}
   if(imgs.length>1){col.insertAdjacentHTML('beforeend','<figure class="pair" style="--n:'+Math.min(imgs.length,3)+'">'+imgs.map(shot).join('')+'</figure>');return;}
   col.insertAdjacentHTML('beforeend','<figure class="'+(alt++%2?'side-fig':'wide')+'">'+shot(imgs[0])+'</figure>');return;}
  if(tg==='BLOCKQUOTE'){if(/buymeacoffee|aportación/i.test(nd.textContent+nd.innerHTML))return;
   if(nd.classList.contains('npf_indented')){col.insertAdjacentHTML('beforeend','<aside class="note"><b>Nota al margen</b>'+nd.innerHTML+'</aside>');return;}
   col.insertAdjacentHTML('beforeend','<div class="pull"><p>'+esc(nd.textContent.trim())+'</p></div>');return;}
  if(/^H[2-6]$/.test(tg)){var a=nd.querySelector('a[href]');
   if(a&&/^\s*»/.test(nd.textContent)){var h=a.getAttribute('href');col.insertAdjacentHTML('beforeend','<a class="cta" href="'+esc(h)+'" target="_blank" rel="noopener"><b>'+esc(a.textContent.trim())+' »</b><span>Entrar</span></a>');return;}
   var hid='s-'+(heads.length+1);heads.push({id:hid,t:nd.textContent.replace(/^\s*»\s*/,'').trim()});
   col.insertAdjacentHTML('beforeend','<h2 id="'+hid+'"><i>»</i>'+esc(heads[heads.length-1].t)+'</h2>');return;}
  if(tg==='UL'){nd.className='ul';col.appendChild(nd);return;}
  if(tg==='P'){
   [].forEach.call(nd.querySelectorAll('b,strong'),function(x){if(x.textContent.trim()==='⩔'){var sp=x.closest('span')||x,br=sp.nextElementSibling;sp.remove();if(br&&br.tagName==='BR')br.remove();}});
   if(!nd.textContent.trim()&&!imgs.length)return;
   if(!lead&&nd.textContent.trim().length>40){nd.className='lead';lead=true;col.appendChild(nd);return;}
   if(lead&&!cap&&nd.textContent.trim().length>80){var w=document.createTreeWalker(nd,NodeFilter.SHOW_TEXT),x;while((x=w.nextNode())&&!x.nodeValue.trim());
    if(x){var v=x.nodeValue.replace(/^\s+/,'');var sp=document.createElement('span');sp.className='cap';sp.textContent=v[0];x.nodeValue=v.slice(1);x.parentNode.insertBefore(sp,x);cap=true;}}
  }
  col.appendChild(nd);
 });
 [].forEach.call(col.querySelectorAll('b'),function(x){if(!x.closest('a,.note,.cta,h2'))x.outerHTML='<strong>'+x.innerHTML+'</strong>';});
 if(srb)col.insertAdjacentHTML('beforeend',serieHTML(srb));
 if(o.tm)col.insertAdjacentHTML('beforeend','<div style="margin-top:30px">'+o.tm+'</div>');
 col.insertAdjacentHTML('beforeend','<div class="sign">'+ESPIRAL+'<div><span class="s">Saúl Castillo</span><small>inconsolata» · <a href="https://saulcastillo.es">saulcastillo.es</a></small></div></div>');
 var toc=heads.length>=2?'<aside class="toc" aria-label="En este post"><nav><span class="caps" style="margin-bottom:6px">En este post</span>'+heads.map(function(h){return '<a href="#'+h.id+'"><i>»</i>'+esc(h.t)+'</a>';}).join('')+'</nav></aside>':'';
 var leg=art.querySelector('.legacy'),endr=finRow(art);
 art.innerHTML=(d<LANZAMIENTO?'<div style="padding-top:20px">'+LEG+'</div>':'')+
  '<div class="crumbs caps"><a href="/">inconsolata</a><i>»</i><a href="/tagged/'+encodeURIComponent(badges[0]||'metablog')+'">'+esc(badges[0]||'metablog')+'</a></div>'+
  '<header class="mhead"><div class="badges">'+badges.map(function(x){return '<span class="badge">'+esc(x)+'</span>';}).join('')+'</div><h1 class="soft'+(t.length>60?' long':'')+'">'+destaca(t)+'</h1>'+
  '<div class="byline"><span>por Saúl Castillo</span><span>'+fecha(d)+'</span><span>'+mins+' minuto'+(mins>1?'s':'')+' de lectura</span></div></header>'+hero+
  '<article class="art">'+toc+'</article>'+endr;
 art.querySelector('.art').appendChild(col);
 if(!toc)col.style.margin='0 auto';
 var pnv=document.querySelector('nav.pn');if(pnv)pnv.remove();
 document.title=quita(t)+' · inconsolata»';
 return lb;
}
