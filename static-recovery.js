/* ==========================================================================
   Zahav - static preview recovery (standalone, no React/TanStack)
   Two independent progressive-enhancement fixes.

   1. Mobile navigation: SSR ships #mobile-nav with the `hidden` class and a
      button with aria-expanded="false". Nothing toggled it once the React
      bundle was removed, so the menu was unreachable on phones. This wires
      the existing button to the existing container - no redesign.

   2. Scroll reveal: 19 elements carry inline
      style="opacity:0;transform:translateY(16px|24px)". The reveal lived in
      the React bundle, so without it that content stayed invisible forever.
      Content is visible by default here; the animation is added only when
      IntersectionObserver exists. If anything fails, or reduced motion is
      requested, everything is simply shown.

   Both fixes are idempotent.
   ========================================================================== */
(function () {
  "use strict";

  var MOBILE_BREAKPOINT = 768; /* matches Tailwind md: (48rem) */

  /* ------------------------------------------------------------ 1. mobile nav */
  function initMobileNav() {
    var btn = document.querySelector('button[aria-controls="mobile-nav"]');
    var nav = document.getElementById("mobile-nav");
    if (!btn || !nav) return;

    var isOpen = false;

    function setOpen(open) {
      isOpen = open;
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      /* `hidden` is the only thing keeping the panel closed; md:hidden in the
         CSS already hides it from md upward. */
      if (open) nav.classList.remove("hidden");
      else nav.classList.add("hidden");
    }

    btn.addEventListener("click", function (ev) {
      ev.preventDefault();
      setOpen(!isOpen);
    });

    /* any internal link inside the panel closes it */
    nav.addEventListener("click", function (ev) {
      var a = ev.target.closest ? ev.target.closest('a[href^="#"]') : null;
      if (a) setOpen(false);
    });

    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" || ev.key === "Esc") {
        if (isOpen) {
          setOpen(false);
          btn.focus();
        }
      }
    });

    /* resizing up to desktop must never leave a stale open panel behind */
    window.addEventListener("resize", function () {
      if (window.innerWidth >= MOBILE_BREAKPOINT && isOpen) setOpen(false);
    });

    setOpen(false); /* normalise whatever the markup shipped with */
  }

  /* --------------------------------------------------------- 2. scroll reveal */
  function initReveal() {
    var nodes = [];
    var all = document.querySelectorAll('[style*="opacity:0"]');
    for (var i = 0; i < all.length; i++) nodes.push(all[i]);
    if (!nodes.length) return;

    var reduce = window.matchMedia
      ? window.matchMedia("(prefers-reduced-motion: reduce)")
      : null;

    /* Guarantee: nothing stays hidden. Runs first and unconditionally, so a
       later failure can never cost content. */
    function showAll() {
      for (var j = 0; j < nodes.length; j++) {
        nodes[j].style.opacity = "1";
        nodes[j].style.transform = "none";
      }
    }

    function reveal(el) {
      el.style.transition = "opacity 700ms ease-out, transform 700ms ease-out";
      el.style.opacity = "1";
      el.style.transform = "none";
    }

    if ((reduce && reduce.matches) || !("IntersectionObserver" in window)) {
      showAll();
      return;
    }

    var observer = new IntersectionObserver(
      function (entries) {
        for (var k = 0; k < entries.length; k++) {
          if (!entries[k].isIntersecting) continue;
          reveal(entries[k].target);
          observer.unobserve(entries[k].target);
        }
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.05 }
    );

    for (var m = 0; m < nodes.length; m++) observer.observe(nodes[m]);

    /* Anything already on screen (direct hash load, refresh, short page) must
       not wait for a scroll that may never come. */
    requestAnimationFrame(function () {
      var vh = window.innerHeight || 0;
      for (var n = 0; n < nodes.length; n++) {
        var r = nodes[n].getBoundingClientRect();
        if (r.top < vh * 0.95 && r.bottom > 0) {
          reveal(nodes[n]);
          observer.unobserve(nodes[n]);
        }
      }
    });

    /* Safety net: if the tab was restored mid-page or the observer never
       fires, reveal everything within a second rather than leave a blank. */
    setTimeout(showAll, 1000);

    if (reduce && reduce.addEventListener) {
      reduce.addEventListener("change", function (e) {
        if (e.matches) showAll();
      });
    }
  }

  function boot() {
    try { initMobileNav(); } catch (e) { /* nav failure must not block reveal */ }
    try { initReveal(); } catch (e) { /* content is visible by default */ }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
