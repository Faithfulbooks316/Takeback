/* Offline support. Online, the newest version always wins; the saved copy is only a fallback. */
const CACHE = "teleprompter-v3";
const ASSETS = ["./", "index.html", "manifest.webmanifest", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png"];
self.addEventListener("install", e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("teleprompter-") && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const net = fetch(e.request, { cache: "no-cache" }).then(r => { if (r.ok && r.status === 200) cache.put(e.request, r.clone()); return r; });
    net.catch(() => {});
    const saved = await cache.match(e.request, { ignoreSearch: true });
    if (!saved) return net.catch(() => e.request.mode === "navigate" ? cache.match("index.html") : Response.error());
    // Slow signal: don't keep them waiting more than 3 seconds.
    return Promise.race([net, new Promise(r => setTimeout(() => r(saved), 3000))]).catch(() => saved);
  })());
});
