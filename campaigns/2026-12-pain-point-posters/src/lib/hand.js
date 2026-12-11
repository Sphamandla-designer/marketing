/* Hand-drawn annotation layer, built on rough.js.
   Every mark is seeded so renders are repeatable, but each still wobbles
   like a real marker stroke. Usage (after fonts load):
     H.circle('#el', {color:'#ff1f7a'})
     H.underline('#el'), H.strike('#el'), H.highlight('#el')
     H.arrow([x1,y1],[x2,y2], {bend:40})
*/
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  let svg, rc, seed = 7;

  function layer() {
    if (svg) return svg;
    const poster = document.querySelector('.poster');
    svg = document.createElementNS(NS, 'svg');
    svg.id = 'ann';
    svg.setAttribute('viewBox', `0 0 ${poster.offsetWidth} ${poster.offsetHeight}`);
    svg.style.width = poster.offsetWidth + 'px'; svg.style.height = poster.offsetHeight + 'px';
    poster.appendChild(svg);
    rc = rough.svg(svg);
    return svg;
  }
  function box(sel) {
    const el = typeof sel === 'string' ? document.querySelector(sel) : sel;
    const r = el.getBoundingClientRect();
    const p = document.querySelector('.poster').getBoundingClientRect();
    return { x: r.left - p.left, y: r.top - p.top, w: r.width, h: r.height };
  }
  function base(o) {
    return Object.assign({
      stroke: o.color || '#d11a2a', strokeWidth: o.width || 4.5,
      roughness: o.roughness ?? 1.4, bowing: o.bowing ?? 1.6,
      seed: o.seed || (seed += 11), disableMultiStroke: !!o.single,
    }, o.rough || {});
  }
  function add(node, o) {
    if (o.opacity) node.setAttribute('opacity', o.opacity);
    node.setAttribute('stroke-linecap', 'round');
    node.setAttribute('stroke-linejoin', 'round');
    layer().appendChild(node);
    return node;
  }

  const H = {
    box,
    circle(sel, o = {}) {
      layer(); const b = box(sel); const px = o.padX ?? 26, py = o.padY ?? 18;
      // open-ended loop: a real hand rarely closes the ellipse neatly
      const cx = b.x + b.w / 2 + (o.dx || 0), cy = b.y + b.h / 2 + (o.dy || 0);
      const rx = b.w / 2 + px, ry = b.h / 2 + py, pts = [];
      const start = o.start ?? -2.6, sweep = o.sweep ?? 6.75;
      for (let i = 0; i <= 40; i++) {
        const t = start + (sweep * i) / 40;
        const k = 1 + 0.035 * Math.sin(i * 1.7);
        pts.push([cx + Math.cos(t) * rx * k, cy + Math.sin(t) * ry * k + i * (o.drift ?? 0.25)]);
      }
      return add(rc.curve(pts, base(o)), o);
    },
    underline(sel, o = {}) {
      layer(); const b = box(sel); const y = b.y + b.h + (o.dy ?? 6);
      const x1 = b.x - (o.ext ?? 6), x2 = b.x + b.w + (o.ext ?? 10);
      const pts = [[x1, y + 2], [x1 + (x2 - x1) * .35, y - 2], [x1 + (x2 - x1) * .7, y + 3], [x2, y - 4]];
      const g = add(rc.curve(pts, base(o)), o);
      if (o.double) add(rc.curve(pts.map(([x, yy], i) => [x + 8 - i * 2, yy + 11]), base(Object.assign({}, o, { width: (o.width || 4.5) * .8 }))), o);
      return g;
    },
    strike(sel, o = {}) {
      layer(); const b = box(sel); const y = b.y + b.h * (o.at ?? .55);
      return add(rc.line(b.x - 8, y + 4, b.x + b.w + 8, y - 6, base(o)), o);
    },
    cross(sel, o = {}) {
      layer(); const b = box(sel), p = o.pad ?? 6;
      add(rc.line(b.x - p, b.y - p, b.x + b.w + p, b.y + b.h + p, base(o)), o);
      return add(rc.line(b.x + b.w + p, b.y - p, b.x - p, b.y + b.h + p, base(o)), o);
    },
    highlight(sel, o = {}) {
      layer(); const b = box(sel); const p = o.pad ?? 6;
      const n = rc.polygon([[b.x - p, b.y + p * .6], [b.x + b.w + p, b.y - p * .2], [b.x + b.w + p * .6, b.y + b.h + p * .4], [b.x - p * .4, b.y + b.h + p]],
        Object.assign(base(o), { stroke: 'none', fill: o.color || '#ffe600', fillStyle: 'solid', roughness: 1.1 }));
      n.setAttribute('style', 'mix-blend-mode:multiply');
      n.setAttribute('opacity', o.opacity || .55);
      layer().insertBefore(n, layer().firstChild);
      return n;
    },
    arrow(a, b, o = {}) {
      layer();
      const bend = o.bend ?? 40;
      const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
      const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy);
      const nx = -dy / L, ny = dx / L;
      const c = [mx + nx * bend, my + ny * bend];
      const shaft = rc.curve([a, [a[0] * .55 + c[0] * .45, a[1] * .55 + c[1] * .45], c, [c[0] * .4 + b[0] * .6, c[1] * .4 + b[1] * .6], b], base(o));
      add(shaft, o);
      // arrow head follows the final tangent
      const tx = b[0] - (c[0] * .4 + b[0] * .6), ty = b[1] - (c[1] * .4 + b[1] * .6);
      const ang = Math.atan2(ty, tx), hl = o.head ?? 24, sp = .5;
      add(rc.line(b[0], b[1], b[0] - hl * Math.cos(ang - sp), b[1] - hl * Math.sin(ang - sp), base(o)), o);
      add(rc.line(b[0], b[1], b[0] - hl * Math.cos(ang + sp), b[1] - hl * Math.sin(ang + sp), base(o)), o);
    },
    path(pts, o = {}) { layer(); return add(rc.curve(pts, base(o)), o); },
    tick(x, y, o = {}) { layer(); const s = o.size || 30; return add(rc.curve([[x, y + s * .45], [x + s * .3, y + s * .85], [x + s, y - s * .2]], base(o)), o); },
    tally(x, y, n, o = {}) {
      layer(); const h = o.h || 46, gap = o.gap || 13;
      for (let i = 0; i < n; i++) {
        const g = Math.floor(i / 5), k = i % 5, gx = x + g * (gap * 5 + 18);
        if (k < 4) add(rc.line(gx + k * gap, y, gx + k * gap + 2, y + h, base(o)), o);
        else add(rc.line(gx - 8, y + h * .75, gx + gap * 3 + 10, y + h * .2, base(o)), o);
      }
    },
  };

  window.H = H;
  window.ready = async function (fn) {
    await document.fonts.ready;
    await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
    try { fn && fn(H); } catch (e) { console.error(e); document.title = 'ERR ' + e.message; }
    window.__done = true;
  };
})();
