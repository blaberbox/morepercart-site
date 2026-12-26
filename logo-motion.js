(() => {
  const logos = [...document.querySelectorAll('img[data-loop]')];
  if (!logos.length || !window.IntersectionObserver || navigator.connection?.saveData) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const visible = new Set();
  const still = new Map(logos.map(img => [img, img.getAttribute('src')]));
  const button = document.createElement('button');
  button.type = 'button';
  button.style.cssText = 'display:block;margin:12px auto;padding:10px 14px;min-height:44px;background:transparent;color:inherit;border:1px solid currentColor;border-radius:24px;font:inherit;font-size:13px;cursor:pointer';
  let paused = false;
  try { paused = localStorage.getItem('pauseLogos') === 'yes'; } catch {}
  function refresh() {
    button.style.display = reduced.matches ? 'none' : 'block';
    button.textContent = paused ? 'Play logos' : 'Pause logos';
    for (const img of logos) {
      const animate = visible.has(img) && !paused && !reduced.matches;
      const src = animate ? img.dataset.loop : still.get(img);
      if (img.getAttribute('src') !== src) img.src = src;
    }
  }
  button.onclick = () => {
    paused = !paused;
    try { localStorage.setItem('pauseLogos', paused ? 'yes' : 'no'); } catch {}
    refresh();
  };
  document.querySelector('footer')?.append(button);
  reduced.addEventListener('change', refresh);
  const observer = new IntersectionObserver(entries => {
    for (const item of entries) {
      if (item.isIntersecting) visible.add(item.target);
      else visible.delete(item.target);
    }
    refresh();
  });
  logos.forEach(img => observer.observe(img));
  refresh();
})();
