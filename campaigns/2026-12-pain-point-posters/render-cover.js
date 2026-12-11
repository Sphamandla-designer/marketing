// Renders src/facebook-cover/*.html to export/facebook-cover/<name>.png at 1640x624
// (Meta's recommended cover upload), plus a preview showing desktop and mobile crops.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const SRC = path.join(__dirname, 'src/facebook-cover'), OUT = path.join(__dirname, 'export/facebook-cover');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 820, height: 312 }, deviceScaleFactor: 2 });
  p.on('pageerror', e => console.log('pageerror', e.message));
  fs.mkdirSync(OUT, { recursive: true });
  for (const f of fs.readdirSync(SRC).filter(f => f.endsWith('.html'))) {
    await p.goto('file://' + path.join(SRC, f));
    await p.waitForFunction(() => window.__done === true);
    await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(OUT, f.replace('.html', '.png')) });
    console.log('ok', f);
  }
  await b.close();
})();
