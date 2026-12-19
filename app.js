/* Nile share: per-person share of Egypt's agreed 55.5 bcm Nile allocation.
   Data: data.js (World Bank population, 1960-2025). No network calls. */
(function () {
  "use strict";

  var N = window.NILE;
  var BCM = N.share_bcm;                 // 55.5 billion m3 / year
  var hist = N.pop.map(function (r) {
    return { y: r[0], pop: r[1], share: (BCM * 1e9) / r[1] };
  });
  var first = hist[0];
  var last = hist[hist.length - 1];

  function byYear(y) {
    for (var i = 0; i < hist.length; i++) if (hist[i].y === y) return hist[i];
    return null;
  }

  // Growth rate over the last ten years of data, per year.
  var p2015 = byYear(2015).pop;
  var g = Math.log(last.pop / p2015) / 10;

  // First year at which the share crosses below t (linear between data years).
  function crossing(t) {
    for (var i = 1; i < hist.length; i++) {
      var a = hist[i - 1], b = hist[i];
      if (a.share > t && b.share <= t) {
        var f = (a.share - t) / (a.share - b.share);
        return a.y + f;
      }
    }
    return null;
  }

  function project(mode) {
    var p = last.pop, out = [];
    for (var y = last.y + 1; y <= 2050; y++) {
      var f = (y - last.y) / (2050 - last.y);
      var r = mode === "a" ? g : g + (0.01 - g) * f;
      p *= Math.exp(r);
      out.push({ y: y, pop: p, share: (BCM * 1e9) / p });
    }
    return out;
  }

  var projA = project("a");
  var projB = project("b");

  var fmt = function (n) { return Math.round(n).toLocaleString("en-US"); };
  var today = last.share;
  // The daily figure (litres per person per day) falls by this much over one
  // year of population growth, and by the per-day figure below within a day.
  var litresPerDay = (today * 1000) / 365;
  var perYearDrop = litresPerDay * g;        // litres/day lost over a year
  var perDayDrop = perYearDrop / 365;        // litres/day lost per day

  // ---- headline numbers -------------------------------------------------
  document.getElementById("share").textContent = fmt(today);
  document.getElementById("perday").textContent = fmt(litresPerDay);
  document.getElementById("perday-en").textContent = fmt(litresPerDay);
  document.getElementById("peryear").textContent = fmt(perYearDrop);
  document.getElementById("peryear-en").textContent = fmt(perYearDrop);
  document.getElementById("perdaydrop").textContent = perDayDrop.toFixed(2);
  document.getElementById("perdaydrop-en").textContent = perDayDrop.toFixed(2);

  var c1000 = crossing(1000), c500 = crossing(500);
  document.getElementById("y1000").textContent = Math.floor(c1000);
  document.getElementById("y500").textContent = Math.floor(c500);

  // ---- chart ------------------------------------------------------------
  var W = 800, H = 340, L = 56, R = 18, T = 16, B = 36;
  var X0 = 1960, X1 = 2050, YMAX = 2200;
  var px = function (y) { return L + ((y - X0) / (X1 - X0)) * (W - L - R); };
  var py = function (v) { return T + (1 - v / YMAX) * (H - T - B); };
  var svg = document.getElementById("chart");
  var NS = "http://www.w3.org/2000/svg";
  function el(name, attrs, text) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) if (attrs.hasOwnProperty(k)) e.setAttribute(k, attrs[k]);
    if (text !== undefined) e.textContent = text;
    svg.appendChild(e);
    return e;
  }
  function path(pts, color, width, dash) {
    var d = pts.map(function (p, i) { return (i ? "L" : "M") + px(p.y).toFixed(1) + " " + py(p.share).toFixed(1); }).join(" ");
    var a = { d: d, fill: "none", stroke: color, "stroke-width": width, "stroke-linejoin": "round", "stroke-linecap": "round" };
    if (dash) a["stroke-dasharray"] = dash;
    return el("path", a);
  }

  // grid
  [0, 500, 1000, 1500, 2000].forEach(function (v) {
    el("line", { x1: L, x2: W - R, y1: py(v), y2: py(v), stroke: v === 0 ? "#c3ced9" : "#eef2f6", "stroke-width": 1 });
    el("text", { x: L - 8, y: py(v) + 4, "text-anchor": "end", "font-size": 11, fill: "#7b8896" }, v.toLocaleString("en-US"));
  });
  // x labels every 10 years
  for (var y = 1960; y <= 2050; y += 10) {
    el("text", { x: px(y), y: H - 12, "text-anchor": "middle", "font-size": 11, fill: "#7b8896" }, String(y));
  }
  // thresholds
  [1000, 500].forEach(function (t) {
    el("line", { x1: L, x2: W - R, y1: py(t), y2: py(t), stroke: "#b3412c", "stroke-width": 1.4, "stroke-dasharray": "6 5", opacity: .85 });
    el("text", { x: L + 8, y: py(t) - 6, "text-anchor": "start", "font-size": 11.5, fill: "#b3412c", "font-weight": 600 }, t.toLocaleString("en-US") + " m³");
  });
  // projection band
  var bandTop = projB.map(function (p) { return px(p.y).toFixed(1) + " " + py(p.share).toFixed(1); });
  var bandBot = projA.slice().reverse().map(function (p) { return px(p.y).toFixed(1) + " " + py(p.share).toFixed(1); });
  el("polygon", { points: bandTop.concat(bandBot).join(" "), fill: "#7fb3c9", opacity: .18 });
  path(projA, "#7fb3c9", 2, "5 4");
  path(projB, "#7fb3c9", 2, "5 4");
  // history
  path(hist, "#0b6e99", 2.8);
  // endpoints
  el("circle", { cx: px(last.y), cy: py(last.share), r: 4, fill: "#0b6e99" });
  el("text", { x: px(last.y) - 8, y: py(last.share) - 10, "text-anchor": "end", "font-size": 12.5, "font-weight": 700, fill: "#0a4f6e" }, fmt(today) + " m³");
  el("circle", { cx: px(first.y), cy: py(first.share), r: 3.4, fill: "#0b6e99" });

  // ---- birth year -------------------------------------------------------
  var sel = document.getElementById("birth");
  for (var yr = first.y; yr <= last.y; yr++) {
    var o = document.createElement("option");
    o.value = String(yr); o.textContent = String(yr);
    sel.appendChild(o);
  }
  var out = document.getElementById("birthout");
  function lang() { return document.documentElement.getAttribute("data-lang"); }
  function renderBirth() {
    var y = parseInt(sel.value, 10);
    if (!y) { out.innerHTML = ""; return; }
    var then = byYear(y).share;
    var down = then - today;
    var pct = Math.round((down / then) * 100);
    if (lang() === "ar") {
      out.innerHTML = "سنة " + y + " كان نصيب الفرد <b>" + fmt(then) + " م³</b> في السنة — النهاردة <b>" + fmt(today) + " م³</b>. نزل <b>" + fmt(down) + " م³</b>، يعني " + pct + "٪.";
    } else {
      out.innerHTML = "In " + y + " the share was <b>" + fmt(then) + " m³</b> a year — today it is <b>" + fmt(today) + " m³</b>. That is <b>" + fmt(down) + " m³</b> less, or " + pct + "%.";
    }
  }
  sel.addEventListener("change", renderBirth);

  // ---- language ---------------------------------------------------------
  var btn = document.getElementById("langbtn");
  function setLang(l) {
    document.documentElement.setAttribute("data-lang", l);
    document.documentElement.setAttribute("lang", l);
    document.documentElement.setAttribute("dir", l === "ar" ? "rtl" : "ltr");
    btn.textContent = l === "ar" ? "English" : "العربية";
    renderBirth();
  }
  btn.addEventListener("click", function () {
    setLang(lang() === "ar" ? "en" : "ar");
  });

  // ?lang=en opens the page in English (handy for sharing a link).
  var q = new URLSearchParams(window.location.search).get("lang");
  if (q === "en" || q === "ar") setLang(q);

  // expose for verification
  window.__nile = {
    today: today, litresPerDay: litresPerDay, perYearDrop: perYearDrop,
    perDayDrop: perDayDrop, c1000: c1000, c500: c500,
    projA2050: projA[projA.length - 1].share, projB2050: projB[projB.length - 1].share,
    growth: g, first: first.share
  };
})();
