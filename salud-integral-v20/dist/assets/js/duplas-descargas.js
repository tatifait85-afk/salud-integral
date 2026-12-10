/* Duplas de relajación: confirma el pago con el Worker (/api/duplas/acceso) y muestra las descargas que corresponden a la compra. */
(function () {
  "use strict";
  var cfg = JSON.parse(document.getElementById("duplas-cfg").textContent);
  var API = "/api/duplas";
  var ARCHIVOS = {
    ansiedad: ["ansiedad-anxiety-20min.mp4", "ansiedad-anxiety-60min.mp3"],
    relajacion: ["relajacion-relax-20min.mp4", "relajacion-relax-60min.mp3"],
    dormir: ["dormir-sleep-20min.mp4", "dormir-sleep-60min.mp3"]
  };
  var form = document.getElementById("acceso-form"), input = document.getElementById("tx");
  var msg = document.getElementById("acceso-msg"), lista = document.getElementById("duplas-lista");
  var btn = form.querySelector("button"), timer = null, intentos = 0, MAX = 18, ocupado = false;

  function say(t, err) { msg.textContent = t || ""; msg.className = "mp-status" + (err ? " err" : ""); }
  function normaliza(v) { return String(v || "").toUpperCase().replace(/[^A-Z0-9]/g, ""); }
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt) e.textContent = txt; return e; }

  function pintar(duplas) {
    lista.innerHTML = ""; lista.hidden = false; form.hidden = true;
    if (duplas.indexOf("elegir") >= 0) {
      var p = el("p", "", cfg.d_choose); lista.appendChild(p);
      ["ansiedad", "relajacion"].forEach(function (d) {
        var b = el("button", "btn btn-terra", cfg.names[d]); b.type = "button"; b.style.marginRight = ".6rem";
        b.addEventListener("click", function () {
          fetch(API + "/elegir", { method: "POST", credentials: "same-origin", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ d: d }) })
            .then(function (r) { return r.json(); }).then(function (j) { if (j && j.ok) pintar(j.duplas); else say(cfg.a_error, true); })
            .catch(function () { say(cfg.a_error, true); });
        });
        lista.appendChild(b);
      });
    }
    ["ansiedad", "relajacion", "dormir"].forEach(function (d) {
      if (duplas.indexOf(d) < 0) return;
      var box = el("div", "mp-card"); box.style.margin = "1rem 0";
      box.appendChild(el("h2", "", cfg.names[d]));
      var fila = el("p");
      ARCHIVOS[d].forEach(function (f, i) {
        var a = el("a", "btn " + (i ? "btn-terra" : "btn-primary"), i ? cfg.d_audio : cfg.d_video);
        a.href = "/privado/duplas/" + f; a.setAttribute("download", f); a.style.margin = "0 .6rem .6rem 0";
        fila.appendChild(a);
      });
      box.appendChild(fila); lista.appendChild(box);
    });
    var tip = el("p", "hint", cfg.d_tip); lista.appendChild(tip);
    var ayuda = el("p", "mp-alt"); var wa = el("a", "", "WhatsApp"); wa.href = cfg.wa; wa.target = "_blank"; wa.rel = "noopener";
    ayuda.appendChild(wa); lista.appendChild(ayuda);
  }

  function estado(mensaje) {
    return fetch(API + "/estado", { credentials: "same-origin", cache: "no-store" }).then(function (r) { return r.json(); }).then(function (j) {
      if (j && j.activo && j.duplas && j.duplas.length) { say(mensaje); pintar(j.duplas); return true; }
      return false;
    });
  }

  function intentar(tx) {
    if (ocupado) return; ocupado = true; btn.disabled = true; say(cfg.a_checking);
    fetch(API + "/acceso", { method: "POST", credentials: "same-origin", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ tx: tx }) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { s: r.status, j: j }; }); })
      .then(function (o) {
        ocupado = false;
        var e = o.j && o.j.estado;
        if (o.s === 200 && o.j.ok) { estado(cfg.a_ok).catch(function () { btn.disabled = false; say(cfg.a_error, true); }); return; }
        if (e === "pendiente") {
          intentos++;
          if (intentos < MAX) { say(cfg.a_wait); timer = setTimeout(function () { intentar(tx); }, 5000); }
          else { btn.disabled = false; say(cfg.a_wait_end + " " + cfg.a_notfound, true); intentos = 0; }
          return;
        }
        btn.disabled = false; intentos = 0;
        if (e === "reembolsado") say(cfg.a_refunded, true);
        else if (e === "limite") say(cfg.a_limit, true);
        else if (e === "expirado") say(cfg.a_expired, true);
        else if (e === "formato") say(cfg.a_notfound, true);
        else say(cfg.a_error, true);
      })
      .catch(function () { ocupado = false; btn.disabled = false; say(cfg.a_error, true); });
  }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault(); clearTimeout(timer); intentos = 0;
    var tx = normaliza(input.value);
    if (tx.length < 8) { say(cfg.a_notfound, true); input.focus(); return; }
    intentar(tx);
  });

  // ¿Ya hay acceso en este dispositivo? Si PayPal o un enlace trae ?tx=..., se usa y se quita de la barra.
  estado(cfg.a_active).then(function (ya) {
    if (ya) return;
    try {
      var q = new URLSearchParams(location.search), tx = normaliza(q.get("tx") || q.get("txn_id"));
      if (tx.length >= 8) { history.replaceState(null, "", location.pathname); input.value = tx; intentar(tx); }
    } catch (e) {}
  }).catch(function () {});
})();
