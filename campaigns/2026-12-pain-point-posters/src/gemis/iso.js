// Wireframe isometric cube cluster — the GEMIS hero motif, drawn as SVG.
function isoCubes(el, cubes, s, stroke){
  const NS='http://www.w3.org/2000/svg', svg=document.createElementNS(NS,'svg');
  svg.setAttribute('width','100%');svg.setAttribute('height','100%');svg.setAttribute('viewBox','0 0 600 500');
  const c=Math.cos(Math.PI/6), P=(x,y,z,ox,oy)=>[ox+(x-y)*c*s, oy+(x+y)*.5*s - z*s];
  cubes.forEach(([x,y,z,ox,oy,a])=>{
    const p=(dx,dy,dz)=>P(x+dx,y+dy,z+dz,ox,oy).join(',');
    const faces=[[p(0,0,1),p(1,0,1),p(1,1,1),p(0,1,1)],[p(1,0,0),p(1,1,0),p(1,1,1),p(1,0,1)],[p(0,1,0),p(1,1,0),p(1,1,1),p(0,1,1)]];
    faces.forEach((f,i)=>{const g=document.createElementNS(NS,'polygon');g.setAttribute('points',f.join(' '));
      g.setAttribute('fill',`rgba(150,187,213,${[.10,.05,.03][i]*(a||1)})`);g.setAttribute('stroke',stroke);g.setAttribute('stroke-width','1.2');svg.appendChild(g);});
  });
  el.appendChild(svg);
}
