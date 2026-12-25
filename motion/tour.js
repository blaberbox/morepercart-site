(() => {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('.reel').forEach(figure => {
    const image = figure.querySelector('img');
    const still = image.getAttribute('src');
    const button = figure.querySelector('button');
    let playing = !reduced.matches, visible = false;
    function update() {
      const src = visible && playing ? still.replace('.webp','.gif') : still;
      if (image.getAttribute('src') !== src) image.src = src;
      button.textContent = playing ? 'Stop animation' : 'Play animation';
    }
    button.onclick = () => { playing = !playing; update(); };
    reduced.addEventListener('change', () => { playing = !reduced.matches; update(); });
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      if (visible) figure.classList.add('arrive');
      update();
    }, {rootMargin:'60px'}).observe(figure);
  });
})();
const chart = document.querySelector('.offer-chart');
if (chart) new IntersectionObserver(([entry]) => {
  chart.classList.toggle('enter', entry.isIntersecting);
}).observe(chart);
