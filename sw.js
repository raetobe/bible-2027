const V='nt2027-1119d771',CORE=['./','chapters.json','manifest.webmanifest','icon-192.png'];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('nt2027-')&&x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
/* network first, saved copy when offline */
addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||!(u.origin===location.origin||/fonts\.(googleapis|gstatic)\.com$/.test(u.host)))return;
e.respondWith(fetch(q).then(r=>{if(r.ok||r.type==='opaque'){const c=r.clone();e.waitUntil(caches.open(V).then(s=>s.put(q,c)))}return r}).catch(()=>caches.match(q,{ignoreSearch:true}).then(r=>r||(q.mode==='navigate'?caches.match('./'):Response.error()))))});
