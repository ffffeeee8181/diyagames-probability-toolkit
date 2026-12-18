self.addEventListener('install', event => {
  event.waitUntil(
    caches.open('diyagames-calc-v1').then(c => c.addAll(['./', './index.html', './manifest.webmanifest', './icon.svg']))
  );
});
self.addEventListener('fetch', event => {
  event.respondWith(caches.match(event.request).then(res => res || fetch(event.request)));
});
