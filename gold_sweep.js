/* ==========================================================================
   Zahav — golden light sweep (tiny initialiser, no dependencies)
   - Tags the logo wordmark and the top-level headings only (h1 + h2).
     h3 card titles are deliberately skipped: 30 simultaneously animated
     text-clipped layers cost frames, 8 do not.
   - The original element is left intact: we only add a class and a
     data-sweep-text copy of its own text, which gold_sweep.css paints.
   - Honours prefers-reduced-motion (the CSS skips the animation entirely).
   - Never touches gold_dust.js, the nav shim or the form handler.
   ========================================================================== */
(function () {
  function init() {
    if (document.documentElement.getAttribute('data-gold-sweep') === 'on') return;

    var nodes = [];

    // 1. Logo / wordmark inside the sticky header
    var logo = document.querySelector('header a[aria-label*="Zahav"] span span');
    if (logo) nodes.push({ el: logo, kind: 'block' });

    // 2. Hero heading + section titles
    var hs = document.querySelectorAll('h1, h2');
    for (var i = 0; i < hs.length; i++) {
      var h = hs[i];
      if (!h.textContent || !h.textContent.trim()) continue;
      nodes.push({ el: h, kind: 'inline' });
    }

    for (var j = 0; j < nodes.length; j++) {
      var el = nodes[j].el;
      if (el.classList.contains('z-gold-sweep')) continue;
      el.setAttribute('data-sweep-text', el.textContent.trim());
      el.classList.add('z-gold-sweep', 'z-gold-sweep--' + nodes[j].kind);
    }

    document.documentElement.setAttribute('data-gold-sweep', 'on');
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init, { once: true });
  } else {
    init();
  }
})();