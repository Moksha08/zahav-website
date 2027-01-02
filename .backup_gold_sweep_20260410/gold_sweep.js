/* ==========================================================================
   Zahav — golden light sweep (tiny initialiser, no dependencies)
   - Tags the logo wordmark and the top-level headings only (h1 + h2).
     h3 card titles are deliberately skipped: 30 simultaneously animated
     text-clipped layers cost frames, 8 do not.
   - The original element is left intact: we only add a class; gold_sweep.css
     paints the moving highlight on an empty ::after overlay (screen blend),
     so the text stays fully visible at every frame.
   - Honours prefers-reduced-motion (the CSS skips the animation entirely).
   - Never touches gold_dust.js, the nav shim or the form handler.
   - Waits for the markup: when the page is a React shell the headings do not
     exist yet at DOMContentLoaded, so a single MutationObserver activates the
     sweep as soon as they appear. Tagging is idempotent, so a later re-render
     can never produce a second animation on the same element and only one
     observer is ever created.
   ========================================================================== */
(function () {
  var FLAG = 'data-gold-sweep';
  var pending = null;          // debounce handle for the observer
  var observer = null;         // the one and only observer

  function collect() {
    var nodes = [];

    // 1. Logo / wordmark inside the sticky header
    var logo = document.querySelector('header a[aria-label*="Zahav"] span span');
    if (logo) nodes.push({ el: logo, kind: 'block' });

    // 2. Hero heading + section titles
    var hs = document.querySelectorAll('h1, h2');
    for (var i = 0; i < hs.length; i++) {
      var h = hs[i];
       if (h.id === 'hero-title') continue;
      if (!h.textContent || !h.textContent.trim()) continue;
      nodes.push({ el: h, kind: 'inline' });
    }

    return nodes;
  }

  function tag(nodes) {
    var added = 0;

    for (var j = 0; j < nodes.length; j++) {
      var el = nodes[j].el;
      if (el.classList.contains('z-gold-sweep')) continue;   // never twice
      el.classList.add('z-gold-sweep', 'z-gold-sweep--' + nodes[j].kind);
      added++;
    }

    return added;
  }

  function init() {
    // Always sweep the nodes that exist right now. The classList check inside
    // tag() is what prevents a second animation, so a re-render that swaps a
    // heading out simply gets the fresh node tagged.
    if (tag(collect()) > 0) {
      document.documentElement.setAttribute(FLAG, 'on');
    }

    // Nothing to animate yet (React has not rendered): watch for it.
    // A single observer, debounced, kept for the page lifetime so a re-render
    // that swaps a heading out gets the new node tagged too.
    if (!observer && window.MutationObserver) {
      observer = new MutationObserver(function () {
        if (pending) clearTimeout(pending);
        pending = setTimeout(function () {
          pending = null;
          init();
        }, 100);
      });
      observer.observe(document.documentElement, { childList: true, subtree: true });
    }
  }

  /* A page in the back/forward cache keeps its JS heap alive but is frozen:
     a live observer plus a queued debounce timer is pure waste while the tab
     sits in history. Tear both down on pagehide; pageshow (including a
     bfcache restore) rebuilds them. init() is idempotent, so this is safe. */
  function teardown() {
    if (pending) { clearTimeout(pending); pending = null; }
    if (observer) { observer.disconnect(); observer = null; }
  }

  window.addEventListener('pagehide', teardown);
  window.addEventListener('pageshow', init);

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init, { once: true });
  } else {
    init();
  }
})();
