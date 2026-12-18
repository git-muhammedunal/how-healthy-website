// How Healthy sitesi: levhaların sayfa kaydıkça belirmesi.
(function () {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const rises = document.querySelectorAll('.rise');
  if (reduce || !('IntersectionObserver' in window)) {
    rises.forEach((el) => el.classList.add('in'));
    return;
  }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  rises.forEach((el) => io.observe(el));
})();
