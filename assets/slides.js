/* Home page slideshow: a native scroller with Previous/Next buttons, dots and arrow keys.
   Moves on by itself every 6 seconds, but not for visitors who ask for reduced motion,
   and it pauses while the pointer or keyboard focus is on it. */
(function () {
  "use strict";
  var root = document.querySelector(".slides");
  if (!root) return;
  var track = root.querySelector(".track");
  var slides = Array.prototype.slice.call(root.querySelectorAll(".slide"));
  var dots = Array.prototype.slice.call(root.querySelectorAll(".dot"));
  var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var current = 0, timer = null, paused = false;

  function go(i, smooth) {
    current = (i + slides.length) % slides.length;
    track.scrollTo({ left: slides[current].offsetLeft, behavior: smooth === false || still ? "auto" : "smooth" });
    mark();
  }
  function mark() {
    dots.forEach(function (d, k) { d.setAttribute("aria-current", k === current ? "true" : "false"); });
  }
  root.querySelector(".prev").addEventListener("click", function () { go(current - 1); });
  root.querySelector(".next").addEventListener("click", function () { go(current + 1); });
  dots.forEach(function (d, k) { d.addEventListener("click", function () { go(k); }); });
  track.addEventListener("keydown", function (e) {
    if (e.key === "ArrowRight") { e.preventDefault(); go(current + 1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); go(current - 1); }
  });
  var t;
  track.addEventListener("scroll", function () {
    clearTimeout(t);
    t = setTimeout(function () {
      var i = Math.round(track.scrollLeft / track.clientWidth);
      if (i !== current && slides[i]) { current = i; mark(); }
    }, 80);
  }, { passive: true });

  function start() {
    if (still || timer) return;
    timer = setInterval(function () { if (!paused && !document.hidden) go(current + 1); }, 6000);
  }
  ["mouseenter", "focusin", "touchstart"].forEach(function (ev) { root.addEventListener(ev, function () { paused = true; }, { passive: true }); });
  ["mouseleave", "focusout"].forEach(function (ev) { root.addEventListener(ev, function () { paused = false; }); });
  mark();
  start();
})();
