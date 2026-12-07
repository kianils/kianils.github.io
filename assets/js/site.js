// Snap carousels: prev/next buttons, live counter, keyboard arrows.
(function () {
  var pad = function (n) { return (n < 10 ? '0' : '') + n; };

  document.querySelectorAll('[data-carousel]').forEach(function (root) {
    var track = root.querySelector('[data-track]');
    var slides = Array.prototype.slice.call(root.querySelectorAll('[data-slide]'));
    var prev = root.querySelector('[data-prev]');
    var next = root.querySelector('[data-next]');
    var count = root.querySelector('[data-count]');
    if (!track || !slides.length) return;

    function current() {
      var left = track.scrollLeft, base = slides[0].offsetLeft;
      var best = 0, bestDist = Infinity;
      slides.forEach(function (s, i) {
        var d = Math.abs(s.offsetLeft - base - left);
        if (d < bestDist) { bestDist = d; best = i; }
      });
      return best;
    }

    function atEnd() { return track.scrollLeft + track.clientWidth >= track.scrollWidth - 4; }

    function update() {
      var i = atEnd() ? slides.length - 1 : current();
      if (count) count.textContent = pad(i + 1) + ' / ' + pad(slides.length);
      if (prev) prev.disabled = track.scrollLeft <= 4;
      if (next) next.disabled = atEnd();
    }

    function go(i) {
      i = Math.max(0, Math.min(i, slides.length - 1));
      var base = slides[0].offsetLeft;
      track.scrollTo({ left: slides[i].offsetLeft - base, behavior: 'smooth' });
    }

    prev && prev.addEventListener('click', function () { go(current() - 1); });
    next && next.addEventListener('click', function () { go(current() + 1); });
    track.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(current() + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(current() - 1); }
    });

    var t;
    track.addEventListener('scroll', function () { clearTimeout(t); t = setTimeout(update, 60); }, { passive: true });
    window.addEventListener('resize', update);
    update();
  });
})();
