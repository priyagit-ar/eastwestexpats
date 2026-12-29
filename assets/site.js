// Mobile menu
{
  const btn = document.querySelector('.menu-btn'), nav = document.getElementById('site-nav');
  if (btn && nav) {
    const set = open => { btn.setAttribute('aria-expanded', open); nav.classList.toggle('open', open); };
    btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
    nav.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { set(false); btn.focus(); } });
    matchMedia('(min-width: 901px)').addEventListener('change', e => e.matches && set(false));
  }
}
// The floating WhatsApp button steps aside while the hero's own WhatsApp button is on screen
{
  const float = document.querySelector('.wa-float'), actions = document.querySelector('.hero .actions');
  if (float && actions && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => float.classList.toggle('away', e.isIntersecting)).observe(actions);
  }
}
// Opening motion on the home page: headline rises, shutters open. Content is fully visible without this file.
{
  const h1 = document.querySelector('.hero h1');
  if (h1 && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const text = h1.textContent.trim();
    h1.setAttribute('aria-label', text);
    h1.innerHTML = text.split(/\s+/).map((w, i) => `<span class="w" aria-hidden="true" style="--i:${i}">${w}</span>`).join(' ');
    document.documentElement.classList.add('motion');
  }
}
