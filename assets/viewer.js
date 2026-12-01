/* Picture viewer: links marked class="zoom" open the large image here on the site, with its
   caption and a Download button, instead of leaving for another site. Arrow keys move between
   the pictures on the page; Esc or the close button closes it. Without script, the link simply
   opens the large image file. */
(function () {
  "use strict";
  var links = Array.prototype.slice.call(document.querySelectorAll("a.zoom"));
  if (!links.length || typeof HTMLDialogElement === "undefined") return;

  var dlg = document.createElement("dialog");
  dlg.className = "viewer";
  dlg.setAttribute("aria-label", "Picture viewer");
  dlg.innerHTML =
    '<figure><img alt=""><figcaption></figcaption></figure>' +
    '<div class="viewer-bar">' +
      '<button type="button" class="v-prev" aria-label="Previous picture">&#8249;</button>' +
      '<a class="v-dl" download>Download</a>' +
      '<button type="button" class="v-next" aria-label="Next picture">&#8250;</button>' +
      '<button type="button" class="v-close" aria-label="Close">&#215;</button>' +
    '</div>';
  document.body.appendChild(dlg);
  var img = dlg.querySelector("img");
  var cap = dlg.querySelector("figcaption");
  var dl = dlg.querySelector(".v-dl");
  var current = 0;

  function captionFor(a) {
    var fig = a.closest("figure");
    var fc = fig && fig.querySelector("figcaption");
    if (fc) {
      // join the caption's parts (title, reading, date) with a dot instead of running them together
      var parts = Array.prototype.slice.call(fc.childNodes).map(function (n) { return n.textContent.trim(); })
        .filter(function (t) { return t; });
      return parts.join(" · ").replace(/ · ([,.])/g, "$1");
    }
    var inner = a.querySelector("img");
    return (inner && inner.alt) || a.textContent.trim();
  }
  function show(i) {
    current = (i + links.length) % links.length;
    var a = links[current];
    var inner = a.querySelector("img");
    img.src = a.getAttribute("href");
    img.alt = (inner && inner.alt) || a.textContent.trim();
    cap.textContent = captionFor(a);
    dl.href = a.getAttribute("href");
    dl.setAttribute("download", a.getAttribute("href").split("/").pop());
    var many = links.length > 1;
    dlg.querySelector(".v-prev").hidden = !many;
    dlg.querySelector(".v-next").hidden = !many;
  }
  links.forEach(function (a, i) {
    a.addEventListener("click", function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button > 0) return;
      e.preventDefault();
      show(i);
      if (!dlg.open) dlg.showModal();
    });
  });
  dlg.querySelector(".v-prev").addEventListener("click", function () { show(current - 1); });
  dlg.querySelector(".v-next").addEventListener("click", function () { show(current + 1); });
  dlg.querySelector(".v-close").addEventListener("click", function () { dlg.close(); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener("keydown", function (e) {
    if (e.key === "ArrowRight") { e.preventDefault(); show(current + 1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); show(current - 1); }
  });
})();
