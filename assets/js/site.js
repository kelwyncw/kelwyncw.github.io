(function () {
  var C = window.OKL || {};
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); };
  var stickerClass = function (st) {
    st = (st || "").toUpperCase();
    if (st === "LIVE") return "sticker sticker--live";
    if (st === "SOLD OUT" || st === "ARCHIVED") return "sticker sticker--plain";
    return "sticker";
  };

  /* project cards */
  var cards = document.getElementById("project-cards");
  if (cards && C.projects) {
    var html = C.projects.map(function (p) {
      return '<a class="card" href="' + esc(p.page || "#") + '">' +
        '<div class="card__media"><img src="assets/img/okl-star.svg" alt=""></div>' +
        '<div class="card__body"><span class="code muted">' + esc(p.code) + ' · ' + esc(p.kind) + '</span>' +
        '<h3>' + esc(p.name) + '</h3><p>' + esc(p.pitch) + '</p></div>' +
        '<span class="' + stickerClass(p.status) + '">' + esc(p.status) + '</span></a>';
    }).join("");
    html += '<div class="card card--placeholder"><span class="code muted">OKL/EXP-' +
      String((C.projects.length || 0) + 1).padStart(3, "0") + '</span><h3>Next experiment</h3>' +
      '<p class="muted">Something new is on the bench. Got an idea? <a href="#contact">Tell us.</a></p></div>';
    cards.innerHTML = html;
  }

  /* lab log */
  var log = document.getElementById("lab-log");
  if (log && C.projects) {
    log.innerHTML = C.projects.map(function (p) {
      return '<tr><td class="code">' + esc(p.code) + '</td><td class="name"><a href="' + esc(p.page || "#") + '">' + esc(p.name) + '</a></td>' +
        '<td class="code">' + esc(p.kind) + '</td><td><span class="' + stickerClass(p.status) + '">' + esc(p.status) + '</span></td>' +
        '<td class="code muted">' + esc(p.date) + '</td></tr>';
    }).join("");
  }

  /* footer socials */
  var soc = document.getElementById("socials");
  if (soc && C.social) {
    var s = C.social, out = [];
    if (s.instagram) out.push('<a href="' + esc(s.instagram) + '" target="_blank" rel="noopener">Instagram ↗</a>');
    if (s.linkedin) out.push('<a href="' + esc(s.linkedin) + '" target="_blank" rel="noopener">LinkedIn ↗</a>');
    if (s.email) out.push('<a href="mailto:' + esc(s.email) + '">Email</a>');
    out.push('<a href="index.html#contact">Contact</a>');
    soc.innerHTML = out.join(" · ");
  }

  /* podcast: player + listen-on tags */
  var player = document.getElementById("player");
  if (player && C.podcast) {
    var id = (C.podcast.spotifyShowId || "").trim();
    if (id) {
      player.innerHTML = '<iframe title="Listen on Spotify" src="https://open.spotify.com/embed/show/' + encodeURIComponent(id) +
        '?utm_source=generator" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>';
    } else {
      player.className = "player player--soon";
      player.innerHTML = '<img src="assets/img/okl-star.svg" alt=""><div><span class="code muted">Episode 01</span>' +
        '<h3>First episode lands soon.</h3><p class="muted" style="margin:6px 0 0">Follow on your podcast app and it will show up the day it drops.</p></div>';
    }
  }
  var listen = document.getElementById("listen");
  if (listen && C.podcast && C.podcast.platforms) {
    listen.innerHTML = C.podcast.platforms.map(function (pl) {
      return pl.url
        ? '<a href="' + esc(pl.url) + '" target="_blank" rel="noopener"><small>Listen on</small>' + esc(pl.name) + ' ↗</a>'
        : '<span><small>Soon on</small>' + esc(pl.name) + '</span>';
    }).join("");
  }

  /* contact form (Web3Forms) */
  var form = document.getElementById("contact-form");
  if (form) {
    var status = document.getElementById("form-status");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var key = (C.web3formsKey || "");
      if (!key) {
        var f = new FormData(form);
        var body = "Name: " + (f.get("name") || "") + "\nEmail: " + (f.get("email") || "") + "\nTopic: " + (f.get("topic") || "") + "\n\n" + (f.get("message") || "");
        window.location.href = "mailto:" + (C.contactEmail || "") + "?subject=" + encodeURIComponent("Outskirt Kids Lab — " + (f.get("topic") || "Hello")) + "&body=" + encodeURIComponent(body);
        status.textContent = "Opening your email app…";
        return;
      }
      var data = new FormData(form);
      data.append("access_key", key);
      data.append("subject", "New message from outskirtkidslab website");
      data.append("from_name", "Outskirt Kids Lab website");
      var btn = form.querySelector("button"); btn.disabled = true; status.textContent = "Sending…";
      fetch("https://api.web3forms.com/submit", { method: "POST", body: data })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          if (j.success) { form.reset(); status.textContent = "Got it. We'll get back to you soon."; }
          else { status.textContent = "That didn't send. Try again, or email us."; }
        })
        .catch(function () { status.textContent = "That didn't send. Try again, or email us."; })
        .finally(function () { btn.disabled = false; });
    });
  }

  var y = document.getElementById("year"); if (y) y.textContent = new Date().getFullYear();
})();
