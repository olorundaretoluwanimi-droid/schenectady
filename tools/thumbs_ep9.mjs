// node tools/thumbs_ep9.mjs → out/thumb_A.jpg, thumb_B.jpg, thumb_C.jpg (thumbs/index.html?v=…)
import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const LIB = process.env.LIB || 'C:/Users/HP/lemo-opuscar';
const { chromium } = await import(pathToFileURL(path.join(LIB, 'node_modules/playwright-core/index.mjs')).href);
const D = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
for (const v of ['A', 'B', 'C']) { await p.goto(pathToFileURL(path.join(D, 'thumbs/index.html')).href + '?v=' + v); await p.waitForFunction(() => window.READY);
  await p.screenshot({ path: path.join(D, `out/thumb_${v}.jpg`), type: 'jpeg', quality: 92 }); }
await b.close(); console.log('thumbs ok');
