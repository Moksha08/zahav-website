/* ==========================================================================
   Zahav - Gold Dust Scroll Trail
   Lightweight canvas particle trail: warm gold / champagne gold dust that
   drifts, twinkles and fades. Passive listeners only, so scrolling and
   tapping are never blocked. Honours prefers-reduced-motion.
   ========================================================================== */
(function () {
  "use strict";

  var MAX_PARTICLES = 34;      // hard cap (spec: 30-40)
  var MOBILE_MAX = 26;         // tighter cap on touch devices
  var SPAWN_GAP = 46;          // ms between spawns while moving
  var LIFETIME_MIN = 620;      // ms
  var LIFETIME_MAX = 1250;
  var GOLD = [
    [212, 169, 79],            // warm gold   #d4a94f
    [243, 220, 155],           // champagne   #f3dc9b
    [232, 196, 120],           // light gold
    [168, 122, 42]             // deep gold   #a87a2a
  ];

  var canvas, ctx, dpr = 1, w = 0, h = 0;
  var particles = [];
  var rafId = null;
  var lastSpawn = 0;
  var running = false;
  var reduced = false;

  var mq = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;

  function isTouch() {
    return ("ontouchstart" in window) || (navigator.maxTouchPoints || 0) > 0;
  }

  function cap() {
    return isTouch() ? MOBILE_MAX : MAX_PARTICLES;
  }

  /* ---------------------------------------------------------------- canvas */
  function sizeCanvas() {
    if (!canvas) return;
    dpr = Math.min(window.devicePixelRatio || 1, 2);   // cap DPR: mobile perf
    w = window.innerWidth;
    h = window.innerHeight;
    canvas.width = Math.floor(w * dpr);
    canvas.height = Math.floor(h * dpr);
    canvas.style.width = w + "px";
    canvas.style.height = h + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function makeCanvas() {
    canvas = document.createElement("canvas");
    canvas.id = "gold-dust-canvas";
    canvas.setAttribute("aria-hidden", "true");
    // Never intercept anything: no pointer, no touch, no scroll blocking.
    canvas.style.cssText = [
      "position:fixed", "inset:0", "z-index:9998",
      "pointer-events:none", "touch-action:auto",
      "contain:strict", "will-change:transform"
    ].join(";");
    document.body.appendChild(canvas);
    ctx = canvas.getContext("2d", { alpha: true });
    sizeCanvas();
  }

  /* ------------------------------------------------------------- particles */
  function spawn(x, y, spread) {
    if (particles.length >= cap()) return;
    var c = GOLD[(Math.random() * GOLD.length) | 0];
    var life = LIFETIME_MIN + Math.random() * (LIFETIME_MAX - LIFETIME_MIN);
    particles.push({
      x: x + (Math.random() - 0.5) * spread,
      y: y + (Math.random() - 0.5) * spread,
      vx: (Math.random() - 0.5) * 0.16,
      vy: -0.05 - Math.random() * 0.16,          // drift gently upward
      r: 0.7 + Math.random() * 1.5,
      age: 0,
      life: life,
      tw: Math.random() * Math.PI * 2,           // twinkle phase
      tws: 0.004 + Math.random() * 0.006,        // twinkle speed
      c: c
    });
  }

  function step() {
    ctx.clearRect(0, 0, w, h);
    for (var i = particles.length - 1; i >= 0; i--) {
      var p = particles[i];
      p.age += 16.7;
      if (p.age >= p.life) { particles.splice(i, 1); continue; }

      p.x += p.vx;
      p.y += p.vy;
      p.vy += 0.0006;                 // barely-there gravity
      p.vx *= 0.995;
      p.tw += p.tws;

      var t = p.age / p.life;
      // fade in fast, out slow; twinkle multiplies the alpha
      var fade = t < 0.15 ? t / 0.15 : 1 - (t - 0.15) / 0.85;
      var twinkle = 0.55 + 0.45 * Math.sin(p.tw);
      var a = Math.max(0, fade * twinkle);
      if (a <= 0.01) continue;

      var col = p.c;
      // soft halo
      var g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r * 3.2);
      g.addColorStop(0, "rgba(" + col[0] + "," + col[1] + "," + col[2] + "," + (a * 0.55).toFixed(3) + ")");
      g.addColorStop(1, "rgba(" + col[0] + "," + col[1] + "," + col[2] + ",0)");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r * 3.2, 0, 6.2832);
      ctx.fill();
      // bright core
      ctx.fillStyle = "rgba(" + col[0] + "," + col[1] + "," + col[2] + "," + a.toFixed(3) + ")";
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r * 0.55, 0, 6.2832);
      ctx.fill();
    }
    rafId = requestAnimationFrame(step);
  }

  function ensureLoop() {
    if (running) return;
    running = true;
    rafId = requestAnimationFrame(step);
  }

  function stopLoopSoon() {
    // let the remaining dust fade out naturally, then sleep (battery friendly)
    setTimeout(function () {
      if (particles.length === 0 && running) {
        cancelAnimationFrame(rafId);
        running = false;
        ctx.clearRect(0, 0, w, h);
      } else if (particles.length > 0) {
        stopLoopSoon();
      }
    }, 1600);
  }

  /* --------------------------------------------------------------- input */
  // A hidden tab still fires rAF in some WebViews, burning battery for dust
  // nobody can see. Suspend the loop and drop the canvas while hidden.
  function onVisibility() {
    if (document.hidden) {
      if (rafId !== null) { cancelAnimationFrame(rafId); rafId = null; }
      running = false;
      particles.length = 0;
      if (ctx) ctx.clearRect(0, 0, w, h);
    }
  }

  function trail(x, y) {
    var now = Date.now();
    if (now - lastSpawn < SPAWN_GAP) return;
    lastSpawn = now;
    spawn(x, y, isTouch() ? 26 : 20);
    if (Math.random() > 0.55) spawn(x, y, 34);   // occasional second mote
    ensureLoop();
    stopLoopSoon();
  }

  function onPointer(e) {
    if (reduced) return;
    if (e.pointerType === "touch" || e.pointerType === "pen") {
      trail(e.clientX, e.clientY);
    } else {
      trail(e.clientX, e.clientY);   // mouse move, desktop
    }
  }

  function onTouchMove(e) {
    if (reduced) return;
    var t = e.touches && e.touches[0];
    if (t) trail(t.clientX, t.clientY);
  }

  function onScroll() {
    if (reduced) return;
    // a soft veil of dust along the trailing edge while scrolling
    var y = window.innerHeight - 6;
    for (var i = 0; i < 2; i++) {
      spawn(window.innerWidth * (0.15 + Math.random() * 0.7), y, 40);
    }
    ensureLoop();
    stopLoopSoon();
  }

  /* --------------------------------------------------------------- boot up */
  function init() {
    if (reduced) return;                 // accessibility: no effect at all
    makeCanvas();

    // passive everywhere: scrolling / tapping is never blocked
    window.addEventListener("pointermove", onPointer, { passive: true });
    window.addEventListener("touchmove", onTouchMove, { passive: true });
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", sizeCanvas, { passive: true });
    document.addEventListener("visibilitychange", onVisibility);

    if (mq) {
      var onChange = function (e) {
        reduced = e.matches;
        if (reduced && canvas) {
          particles.length = 0;
          ctx.clearRect(0, 0, w, h);
          canvas.style.display = "none";
        } else if (canvas) {
          canvas.style.display = "block";
        }
      };
      if (mq.addEventListener) mq.addEventListener("change", onChange);
      else if (mq.addListener) mq.addListener(onChange);
    }
  }

  if (mq && mq.matches) reduced = true;
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();