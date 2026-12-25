(() => {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const save = navigator.connection?.saveData;
  document.querySelectorAll('.reel, #demo').forEach(container => {
    const still = container.querySelector('img');
    const button = container.querySelector('button');
    const video = document.createElement('video');
    if (!video.canPlayType('video/mp4; codecs="avc1.64001f"')) return;
    video.muted = video.defaultMuted = video.playsInline = video.loop = true;
    video.setAttribute('aria-hidden', 'true');
    video.preload = 'none';
    const src = still.getAttribute('src').replace('cart-still','cart-loop').replace('.webp','.mp4');
    let enabled = !reduced.matches && !save, visible = false;
    const label = () => button.textContent = enabled ? 'Pause animation' : 'Play animation';
    function sync() {
      label();
      if (!enabled || !visible || document.hidden) {
        video.pause();
        return;
      }
      if (!video.hasAttribute('src')) {
        still.after(video);
        video.src = src;
      }
      video.play().catch(error => {
        if (error.name === 'AbortError') return;
        video.classList.remove('ready');
        enabled = false;
        label();
      });
    }
    video.onplaying = () => video.classList.add('ready');
    button.hidden = false;
    button.onclick = () => { enabled = !enabled; sync(); };
    reduced.addEventListener('change', () => {
      enabled = !reduced.matches && !save;
      if (!enabled) video.classList.remove('ready');
      sync();
    });
    document.addEventListener('visibilitychange',sync);
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      sync();
    },{threshold:0.05}).observe(still);
  });
})();
const chart = document.querySelector('.offer-chart');
if (chart) new IntersectionObserver(([entry]) => {
  chart.classList.toggle('enter', entry.isIntersecting);
}).observe(chart);
