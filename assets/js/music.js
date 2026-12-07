// Cozy background music, composed for this site and synthesized live with the
// Web Audio API (no audio files). Browsers only allow sound after the visitor
// interacts with the page, so playback begins on the first click/tap/key
// unless the visitor has turned music off (remembered in localStorage).
(function () {
  var btn = document.querySelector('[data-music]');
  if (!btn || !(window.AudioContext || window.webkitAudioContext)) { if (btn) btn.hidden = true; return; }
  var label = btn.querySelector('[data-music-label]');

  var KEY = 'lk-music';
  function pref() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function save(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  // ---- score: F major, 8 bars of eighth notes (0 = rest) ----------------
  var BPM = 76, EIGHTH = 60 / BPM / 2;
  var MELODY = [
    [69, 0, 72, 0, 74, 72, 69, 0],   // F
    [67, 0, 69, 0, 65, 0, 62, 0],    // Dm
    [65, 67, 69, 0, 70, 69, 67, 0],  // Bb
    [64, 0, 67, 0, 72, 0, 0, 0],     // C
    [69, 0, 72, 0, 77, 76, 74, 0],   // F
    [72, 0, 74, 72, 69, 0, 67, 0],   // Dm
    [65, 0, 67, 69, 70, 0, 74, 72],  // Bb
    [67, 0, 64, 0, 65, 0, 0, 0]      // C -> F
  ];
  var CHORDS = [[53, 57, 60], [50, 53, 57], [46, 50, 53], [48, 52, 55]];

  var ctx, master, wet, lp, playing = false, timer = null, nextTime = 0, step = 0;
  function hz(m) { return 440 * Math.pow(2, (m - 69) / 12); }

  function setup() {
    ctx = new (window.AudioContext || window.webkitAudioContext)();
    var comp = ctx.createDynamicsCompressor();
    comp.threshold.value = -18; comp.ratio.value = 3;
    comp.connect(ctx.destination);
    master = ctx.createGain(); master.gain.value = 0; master.connect(comp);
    lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 2600; lp.connect(master);
    // soft echo
    var delay = ctx.createDelay(1); delay.delayTime.value = EIGHTH * 3;
    var fb = ctx.createGain(); fb.gain.value = 0.28;
    wet = ctx.createGain(); wet.gain.value = 0.22;
    wet.connect(delay); delay.connect(fb); fb.connect(delay); delay.connect(lp);
  }

  function voice(type, freq, t, peak, decay, dest) {
    var o = ctx.createOscillator(), g = ctx.createGain();
    o.type = type; o.frequency.value = freq;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(peak, t + 0.012);
    g.gain.exponentialRampToValueAtTime(0.0001, t + decay);
    o.connect(g); g.connect(dest || lp);
    o.start(t); o.stop(t + decay + 0.05);
    return g;
  }

  function bell(m, t, vol) {                 // marimba-like melody voice
    var g = voice('sine', hz(m), t, vol, 0.9);
    g.connect(wet);
    voice('sine', hz(m) * 4, t, vol * 0.12, 0.25);
    voice('triangle', hz(m), t, vol * 0.35, 0.5);
  }

  function pad(chord, t, len) {
    chord.forEach(function (m, i) {
      [0, 4].forEach(function (cents) {
        var o = ctx.createOscillator(), g = ctx.createGain();
        o.type = i === 0 ? 'triangle' : 'sine';
        o.frequency.value = hz(m); o.detune.value = cents;
        g.gain.setValueAtTime(0.0001, t);
        g.gain.linearRampToValueAtTime(0.022, t + 0.5);
        g.gain.setValueAtTime(0.022, t + len - 0.3);
        g.gain.linearRampToValueAtTime(0.0001, t + len + 0.6);
        o.connect(g); g.connect(lp);
        o.start(t); o.stop(t + len + 0.7);
      });
    });
  }

  var noise;
  function tick(t, vol) {                    // soft shaker on the off-beats
    if (!noise) {
      noise = ctx.createBuffer(1, ctx.sampleRate * 0.05, ctx.sampleRate);
      var d = noise.getChannelData(0);
      for (var i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length);
    }
    var s = ctx.createBufferSource(), hp = ctx.createBiquadFilter(), g = ctx.createGain();
    s.buffer = noise; hp.type = 'highpass'; hp.frequency.value = 7000; g.gain.value = vol;
    s.connect(hp); hp.connect(g); g.connect(master); s.start(t);
  }

  function schedule(t, n) {
    var bar = Math.floor(n / 8) % 8, e = n % 8, chord = CHORDS[bar % 4];
    if (e === 0) pad(chord, t, EIGHTH * 8);
    if (e === 0 || e === 4) voice('sine', hz(chord[0] - 12), t, 0.16, EIGHTH * 3.5);
    if (e === 6) voice('sine', hz(chord[2] - 12), t, 0.08, EIGHTH * 1.5);
    var m = MELODY[bar][e];
    if (m) bell(m, t + (e % 2 ? 0.018 : 0), 0.11);           // a touch of swing
    if (e % 2 === 1) tick(t, 0.035);
    if (bar === 7 && e === 6) bell(84, t, 0.035);              // little sparkle at the turnaround
  }

  function loop() {
    while (nextTime < ctx.currentTime + 0.15) { schedule(nextTime, step); nextTime += EIGHTH; step++; }
  }

  function render() {
    btn.setAttribute('aria-pressed', playing ? 'true' : 'false');
    label.textContent = playing ? 'Music on' : 'Play music';
  }

  function start() {
    if (!ctx) setup();
    if (playing) return;
    playing = true;
    ctx.resume();
    nextTime = ctx.currentTime + 0.1; step = 0;
    master.gain.cancelScheduledValues(ctx.currentTime);
    master.gain.setValueAtTime(master.gain.value, ctx.currentTime);
    master.gain.linearRampToValueAtTime(0.55, ctx.currentTime + 2.5);
    timer = setInterval(loop, 30);
    render();
  }

  function stop() {
    if (!playing) return;
    playing = false;
    master.gain.cancelScheduledValues(ctx.currentTime);
    master.gain.setValueAtTime(master.gain.value, ctx.currentTime);
    master.gain.linearRampToValueAtTime(0, ctx.currentTime + 0.6);
    clearInterval(timer);
    setTimeout(function () { if (!playing) ctx.suspend(); }, 900);
    render();
  }

  btn.addEventListener('click', function () {
    disarm();
    if (playing) { stop(); save('off'); } else { start(); save('on'); }
  });

  // Start on the first interaction anywhere, unless the visitor opted out.
  function firstInteraction(e) {
    if (btn.contains(e.target)) return;
    disarm();
    start();
  }
  function arm() {
    document.addEventListener('pointerdown', firstInteraction, true);
    document.addEventListener('keydown', firstInteraction, true);
  }
  function disarm() {
    document.removeEventListener('pointerdown', firstInteraction, true);
    document.removeEventListener('keydown', firstInteraction, true);
  }

  document.addEventListener('visibilitychange', function () {
    if (!ctx) return;
    if (document.hidden) ctx.suspend(); else if (playing) ctx.resume();
  });

  render();
  if (pref() !== 'off') arm();
})();
