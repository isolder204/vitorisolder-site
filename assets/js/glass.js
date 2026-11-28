(function () {
  if (!document.documentElement.classList.contains('lg')) return;
  if (!matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  const SEL = '.btn,.btn-nav,.btn-yellow,.cta-final-btn,.btn-b2b-hero,.btn-b2b-ghost,.btn-cta-primary,.btn-cta-ghost,.pilar-btn,.cta-banner-btn,.btn-home,.ao-wa-btn';
  let target = null, raf = 0, x = 0, y = 0;
  function paint() {
    raf = 0;
    if (!target) return;
    const r = target.getBoundingClientRect();
    target.style.setProperty('--mx', ((x - r.left) / r.width * 100).toFixed(1) + '%');
    target.style.setProperty('--my', ((y - r.top) / r.height * 100 - 60).toFixed(1) + '%');
  }
  document.addEventListener('pointermove', e => {
    const el = e.target.closest && e.target.closest(SEL);
    if (target && target !== el) { target.style.removeProperty('--mx'); target.style.removeProperty('--my'); }
    target = el; x = e.clientX; y = e.clientY;
    if (target && !raf) raf = requestAnimationFrame(paint);
  }, { passive: true });
})();
