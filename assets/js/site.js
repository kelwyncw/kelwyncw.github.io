(function () {
  var C = window.OKL || {};
  var L = (document.documentElement.lang || "en").toLowerCase().indexOf("zh") === 0 ? "zh" : "en";
  var root = document.body.getAttribute("data-root") || "";
  var t = function (v) { return v && typeof v === "object" ? (v[L] || v.en || "") : (v || ""); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); };
  var T = {
    en: { next: "Next experiment", nextBody: 'Something new is on the bench. Got an idea? <a href="contact.html">Tell us.</a>',
          listenOn: "Listen on", soonOn: "Soon on", contact: "Contact",
          epTitle: "First episode lands soon.", epBody: "Follow on your podcast app and it will show up the day it drops.", ep: "Episode 01" },
    zh: { next: "下一個實驗", nextBody: '有新嘢準備緊。有好主意？<a href="contact.html">話我哋知。</a>',
          listenOn: "收聽：", soonOn: "即將登陸", contact: "聯絡",
          epTitle: "第一集即將推出。", epBody: "喺你嘅 podcast app 追蹤，一推出就會收到。", ep: "第一集" }
  }[L];
  var stickerClass = function (st) {
    st = (st || "").toUpperCase();
    if (st === "LIVE") return "sticker sticker--live";
    if (st === "SOLD OUT" || st === "ARCHIVED") return "sticker sticker--plain";
    return "sticker";
  };
  var mailto = "mailto:" + (C.contactEmail || "") + "?subject=" + encodeURIComponent("Outskirt Kids Lab");

  /* every "Get in touch" button with data-mail opens the email app */
  Array.prototype.forEach.call(document.querySelectorAll("[data-mail]"), function (a) { a.href = mailto; });
  Array.prototype.forEach.call(document.querySelectorAll("[data-email-text]"), function (el) { el.textContent = C.contactEmail || ""; });

  /* project cards */
  var cards = document.getElementById("project-cards");
  if (cards && C.projects) {
    var html = C.projects.map(function (p) {
      return '<a class="card" href="' + esc(p.page || "#") + '">' +
        '<div class="card__media"><img src="' + root + 'assets/img/okl-star.svg" alt=""></div>' +
        '<div class="card__body"><span class="code muted">' + esc(p.code) + ' · ' + esc(t(p.kind)) + '</span>' +
        '<h3>' + esc(t(p.name)) + '</h3><p>' + esc(t(p.pitch)) + '</p></div>' +
        '<span class="' + stickerClass(p.status) + '">' + esc(p.status) + '</span></a>';
    }).join("");
    html += '<div class="card card--placeholder"><span class="code muted">OKL/EXP-' +
      String((C.projects.length || 0) + 1).padStart(3, "0") + '</span><h3>' + T.next + '</h3>' +
      '<p class="muted">' + T.nextBody + '</p></div>';
    cards.innerHTML = html;
  }

  /* lab log */
  var log = document.getElementById("lab-log");
  if (log && C.projects) {
    log.innerHTML = C.projects.map(function (p) {
      return '<tr><td class="code">' + esc(p.code) + '</td><td class="name"><a href="' + esc(p.page || "#") + '">' + esc(t(p.name)) + '</a></td>' +
        '<td class="code">' + esc(t(p.kind)) + '</td><td><span class="' + stickerClass(p.status) + '">' + esc(p.status) + '</span></td>' +
        '<td class="code muted">' + esc(p.date) + '</td></tr>';
    }).join("");
  }

  /* socials (footer + contact page) */
  var socialLinks = function () {
    var s = C.social || {}, out = [];
    if (s.instagram) out.push('<a href="' + esc(s.instagram) + '" target="_blank" rel="noopener">Instagram ↗</a>');
    if (s.linkedin) out.push('<a href="' + esc(s.linkedin) + '" target="_blank" rel="noopener">LinkedIn ↗</a>');
    if (s.youtube) out.push('<a href="' + esc(s.youtube) + '" target="_blank" rel="noopener">YouTube ↗</a>');
    return out;
  };
  var soc = document.getElementById("socials");
  if (soc) soc.innerHTML = socialLinks().concat(['<a href="contact.html">' + T.contact + '</a>']).join(" · ");
  var soc2 = document.getElementById("contact-socials");
  if (soc2) { var l = socialLinks(); soc2.innerHTML = l.join(""); if (!l.length) soc2.style.display = "none"; }

  /* podcast: player + listen-on tags */
  var player = document.getElementById("player");
  if (player && C.podcast) {
    var id = (C.podcast.spotifyShowId || "").trim();
    if (id) {
      player.innerHTML = '<iframe title="Spotify" src="https://open.spotify.com/embed/show/' + encodeURIComponent(id) +
        '?utm_source=generator" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>';
    } else {
      player.className = "player player--soon";
      player.innerHTML = '<img src="' + root + 'assets/img/okl-star.svg" alt=""><div><span class="code muted">' + T.ep + '</span>' +
        '<h3>' + T.epTitle + '</h3><p class="muted" style="margin:6px 0 0">' + T.epBody + '</p></div>';
    }
  }
  var listen = document.getElementById("listen");
  if (listen && C.podcast && C.podcast.platforms) {
    listen.innerHTML = C.podcast.platforms.map(function (pl) {
      return pl.url
        ? '<a href="' + esc(pl.url) + '" target="_blank" rel="noopener"><small>' + T.listenOn + '</small>' + esc(pl.name) + ' ↗</a>'
        : '<span><small>' + T.soonOn + '</small>' + esc(pl.name) + '</span>';
    }).join("");
  }

  /* tarot links */
  var tl = document.getElementById("tarot-links");
  if (tl && C.tarot) {
    var b = [];
    if (C.tarot.youtube) b.push('<a class="btn" style="background:#1a1a1a;color:#f3f0e8" href="' + esc(C.tarot.youtube) + '" target="_blank" rel="noopener">YouTube ↗</a>');
    if (C.tarot.links) b.push('<a class="btn' + (C.tarot.youtube ? '' : '" style="background:#1a1a1a;color:#f3f0e8') + '" href="' + esc(C.tarot.links) + '" target="_blank" rel="noopener">' + (L === "zh" ? "所有連結 ↗" : "All links ↗") + '</a>');
    tl.innerHTML = b.join("");
  }

  var y = document.getElementById("year"); if (y) y.textContent = new Date().getFullYear();
})();
