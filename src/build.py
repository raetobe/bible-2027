"""src/index.html 로 저장소 맨 위의 사이트 파일(index.html, manifest.webmanifest, sw.js)을 만든다."""
import re, pathlib, hashlib
root = pathlib.Path(__file__).resolve().parent
out = root.parent
URL = 'https://raetobe.github.io/bible-2027/'
t = (root / 'index.html').read_text(encoding='utf-8')
t = t.replace('<html lang="ko">', '<html lang="ko" data-app>')
t = re.sub(r'<meta name="claude:search"[^>]*>\n', '', t)
t = re.sub(r'<claude-(\w+)></claude-\1>', '', t)
head = f'''<meta name="description" content="평일마다 한 장씩, 마태오 복음서 1장부터 요한 묵시록 22장까지 함께 읽는 체크표">
<meta property="og:title" content="2027 신약 완독">
<meta property="og:description" content="평일마다 한 장씩, 마태오부터 묵시록까지 함께 읽어요">
<meta property="og:type" content="website">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="theme-color" content="#1a1020">
<meta name="apple-mobile-web-app-title" content="신약 완독">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-180.png">
'''
t = t.replace('<link rel="preconnect"', head + '<link rel="preconnect"', 1)
t = t.replace('</body></html>', "<script>if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{})</script>\n</body></html>")
(out / 'index.html').write_text(t, encoding='utf-8')
(out / 'manifest.webmanifest').write_text('''{
  "name": "2027 신약 완독", "short_name": "신약 완독", "lang": "ko",
  "start_url": "./", "scope": "./", "display": "standalone",
  "background_color": "#1a1020", "theme_color": "#1a1020",
  "icons": [
    {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
    {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
    {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}
  ]
}
''', encoding='utf-8')
ver = hashlib.sha256((t + (out / 'chapters.json').read_text(encoding='utf-8')).encode()).hexdigest()[:8]
(out / 'sw.js').write_text('''const V='nt2027-%s',CORE=['./','chapters.json','manifest.webmanifest','icon-192.png'];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('nt2027-')&&x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
/* network first, saved copy when offline */
addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||!(u.origin===location.origin||/fonts\\.(googleapis|gstatic)\\.com$/.test(u.host)))return;
e.respondWith(fetch(q).then(r=>{if(r.ok||r.type==='opaque'){const c=r.clone();e.waitUntil(caches.open(V).then(s=>s.put(q,c)))}return r}).catch(()=>caches.match(q,{ignoreSearch:true}).then(r=>r||(q.mode==='navigate'?caches.match('./'):Response.error()))))});
''' % ver, encoding='utf-8')
print('built', ver)
