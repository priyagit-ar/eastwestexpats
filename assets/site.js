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
// Entrance and scroll motion. Content is fully visible without this file.
{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('motion');

    // Headline: rise word by word
    const h1 = document.querySelector('.hero h1');
    if (h1) {
      const words = h1.textContent.trim().split(/\s+/);
      h1.setAttribute('aria-label', h1.textContent.trim());
      h1.innerHTML = words.map((w, i) => `<span class="w" aria-hidden="true" style="--i:${i}">${w}</span>`).join(' ');
    }

    // Things that slide in as they scroll into view, staggered inside each group
    const groups = [
      ['.about img, .about .copy > *'],
      ['.services .intro > *'],
      ['.group'],
      ['.stories .intro > *, .quotes figure'],
      ['.process .intro > *, .steps li, .steps-wrap img'],
      ['.contact .intro > *, .card'],
      ['.posts > a']
    ];
    for (const [sel] of groups) {
      document.querySelectorAll(sel).forEach((el, i) => {
        el.classList.add('reveal');
        el.style.setProperty('--d', i % 6);
      });
    }

    const io = new IntersectionObserver(entries => {
      for (const e of entries) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      }
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    document.querySelectorAll('.reveal, .oars').forEach(el => io.observe(el));
  }
}
