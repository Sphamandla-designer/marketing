// Faceted triangle shards — the Studio motif. Drawn as flat SVG with soft gradients.
function shards(list){
  const NS='http://www.w3.org/2000/svg', s=document.createElementNS(NS,'svg');
  s.setAttribute('class','shards');s.setAttribute('viewBox','0 0 1080 1350');
  s.innerHTML=`<defs><linearGradient id="gp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5aa0"/><stop offset="1" stop-color="#ff1f7a"/></linearGradient>
  <linearGradient id="go" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb07a"/><stop offset="1" stop-color="#ff7a12"/></linearGradient>
  <linearGradient id="gg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d7d9de"/></linearGradient></defs>`+
  list.map(([pts,f,o,line])=>line?`<polygon points="${pts}" fill="none" stroke="${f}" stroke-width="2" opacity="${o}"/>`:`<polygon points="${pts}" fill="url(#${f})" opacity="${o}"/>`).join('');
  document.querySelector('.poster').prepend(s);
}
