/* 740 Publishing: 3D-Intro des Logos auf der Startseite.
   Ablauf: Ein geschlossenes Buch steht da, legt sich hin und schlägt auf. Aus dem offenen Buch werden die Buchseiten
   des Logos, dann steigen nacheinander die 7, die 4 und die 0 heraus, PUBLISHING klappt hoch, die Linie wächst, Aufleuchten.
   Danach wird das echte Logo-Bild eingeblendet und die Bühne entfernt.
   Läuft beim Öffnen und Neuladen der Startseite, nicht beim Zurückkommen von einer eigenen Unterseite und nicht bei
   „Bewegung reduzieren“ (gesteuert über die Klasse intro3d am <html>, gesetzt im Inline-Skript vor der .logobox). */
(function () {
  var root = document.documentElement;
  if (!root.classList.contains("intro3d")) return;
  var box = document.querySelector(".hero .logobox");
  var logo = box && box.querySelector(".logo");
  if (!box || !logo || !box.animate) { root.classList.remove("intro3d"); return; }

  var css = document.createElement("style");
  css.textContent =
    ".logo3d{position:relative;display:inline-block;line-height:0}" +
    ".logo3d-stage{position:absolute;inset:0;perspective:1300px;perspective-origin:50% 40%;pointer-events:none;z-index:3;transition:opacity .7s ease}" +
    ".logo3d-stage img{position:absolute;max-width:none;backface-visibility:hidden;will-change:transform,opacity;opacity:0}" +
    ".logo3d-glow{position:absolute;left:0;right:0;top:-10%;bottom:5%;background:radial-gradient(closest-side,rgba(255,228,165,.6),rgba(201,164,92,.2) 55%,transparent);opacity:0}" +
    ".b3d,.b3d *{position:absolute;left:0;top:0;transform-style:preserve-3d}" +
    ".b3d{opacity:0;will-change:transform,opacity}" +
    ".b3d .f{backface-visibility:hidden}" +
    ".b3d .cover{background:url(logo.png) 50% 46%/74% no-repeat,linear-gradient(150deg,#2a2016,#120e09 60%,#1c150e);" +
      "border-radius:2px 5px 5px 2px;box-shadow:inset 0 0 0 var(--r1) #17120c,inset 0 0 0 calc(var(--r1) + 1.5px) #c9a45c,inset 0 0 0 calc(var(--r1) + 3px) #17120c,inset 0 0 0 calc(var(--r1) + 4px) rgba(201,164,92,.5)}" +
    ".b3d .page{background:repeating-linear-gradient(180deg,transparent 0 6px,rgba(90,70,40,.22) 6px 7px) 18% 14%/66% 72% no-repeat," +
      "linear-gradient(90deg,#b9a780,#efe6cf 14%,#f3ebd6 86%,#d9cba8);border-radius:1px 4px 4px 1px}" +
    ".b3d .page.l{background:repeating-linear-gradient(180deg,transparent 0 6px,rgba(90,70,40,.22) 6px 7px) 16% 14%/66% 72% no-repeat," +
      "linear-gradient(270deg,#b9a780,#efe6cf 14%,#f3ebd6 86%,#d9cba8);border-radius:4px 1px 1px 4px}" +
    ".b3d .edge{background:repeating-linear-gradient(0deg,#e9dfc6 0 1px,#c9b993 1px 2px)}" +
    ".b3d .edge.h{background:repeating-linear-gradient(90deg,#e9dfc6 0 1px,#c9b993 1px 2px)}" +
    ".b3d .back{background:#120e09}";
  document.head.appendChild(css);

  // Lage der Logo-Teile in Prozent des Logos (987 × 761 px), aus logo.png ausgeschnitten
  var T = [["sieben",5.167,4.731,43.972,60.315],["vier",30.395,1.708,28.673,60.578],["null",58.967,5.125,35.36,45.861],
    ["seite-l",2.736,56.505,46.505,10.907],["seite-r",50.76,48.62,46.505,18.791],["ruecken",5.978,62.418,87.943,8.279],
    ["linie-l",12.766,92.51,32.624,.788],["linie-r",54.61,92.51,32.523,.788],["marke",48.328,89.75,3.242,8.541],
    ["b0",1.317,76.478,5.167,8.804],["b1",11.753,76.478,6.687,8.936],["b2",23.607,76.478,5.572,8.804],
    ["b3",34.549,76.478,5.268,8.804],["b4",44.681,76.478,2.533,8.804],["b5",52.584,76.478,4.458,8.936],
    ["b6",62.107,76.478,6.687,8.804],["b7",73.658,76.478,2.533,8.804],["b8",80.851,76.61,6.991,8.804],
    ["b9",92.3,76.478,6.484,8.936]];

  // Bühne neben (nicht in) der .logobox, weil deren CSS-Maske alles außerhalb der Logoform abschneidet
  var hold = document.createElement("span"); hold.className = "logo3d";
  box.parentNode.insertBefore(hold, box); hold.appendChild(box);
  var stage = document.createElement("span"); stage.className = "logo3d-stage"; stage.setAttribute("aria-hidden", "true");
  var glow = document.createElement("span"); glow.className = "logo3d-glow"; stage.appendChild(glow);
  hold.appendChild(stage);

  var imgs = T.map(function (t) {
    var i = new Image(); i.alt = ""; i.decoding = "async"; i.src = "assets/logo3d/" + t[0] + ".webp";
    i.style.cssText = "left:" + t[1] + "%;top:" + t[2] + "%;width:" + t[3] + "%;height:" + t[4] + "%";
    stage.appendChild(i); return i;
  });

  var fertig = false;
  function zurueck() { if (hold.parentNode) { hold.parentNode.insertBefore(box, hold); hold.remove(); } }
  function notfall() {  // Sicherheitsnetz: Logo sofort normal zeigen, Bühne weg
    if (fertig) return; fertig = true; root.setAttribute("data-intro", "fertig");
    logo.style.animation = "none"; logo.style.opacity = "1"; logo.style.transform = "none"; zurueck();
  }
  // Was auch immer passiert (Fehler, sehr langsames Gerät): spätestens nach 8 Sekunden steht das Logo da
  setTimeout(notfall, 8000);
  function aufraeumen() {
    if (fertig) return; fertig = true; root.setAttribute("data-intro", "fertig");
    root.classList.add("intro3d-da");
    setTimeout(function () {
      logo.style.animation = "none"; logo.style.opacity = "1"; logo.style.transform = "none";
      zurueck(); root.classList.remove("intro3d-da");  // intro3d bleibt, damit die Texte nicht neu starten
    }, 800);
  }
  // Notbremse: Laden die Teile nicht schnell genug, kommt das Logo ganz normal
  var bremse = setTimeout(function () { if (!fertig) { fertig = true; root.setAttribute("data-intro", "fertig"); zurueck(); root.classList.remove("intro3d"); } }, 2500);

  function el(cls, w, h, tf, parent) {
    var d = document.createElement("span"); d.className = cls;
    d.style.width = w + "px"; d.style.height = h + "px"; if (tf) d.style.transform = tf;
    (parent || stage).appendChild(d); return d;
  }

  Promise.all(imgs.map(function (i) { return i.decode ? i.decode().catch(function () {}) : Promise.resolve(); })).then(function () {
    if (fertig) return; clearTimeout(bremse);
    try {
    var r = stage.getBoundingClientRect(), SW = r.width, SH = r.height;
    var W = SW * .34, H = W * 1.4, D = Math.max(6, W * .09);   // Buchgröße (eine Hälfte) und Dicke
    var sx = SW * .5, sy = SH * .64;                            // Buchrücken des Logos
    stage.style.setProperty("--r1", Math.round(W * .05) + "px");

    // --- 3D-Buch: rechte Hälfte (Seitenblock) + Deckel, der sich um den Rücken nach links öffnet
    var pos = el("b3d", 0, 0);
    var tilt = el("", 0, 0, "", pos);
    var block = el("", W, H, "translate3d(0," + (-H / 2) + "px,0)", tilt);
    el("f back", W, H, "rotateY(180deg)", block);
    el("f page", W, H, "translateZ(" + D + "px)", block);
    el("edge", W, D, "translateY(" + H + "px) rotateX(90deg)", block).style.transformOrigin = "0 0";
    el("edge h", D, H, "translateX(" + W + "px) rotateY(-90deg)", block).style.transformOrigin = "0 0";
    el("edge", W, D, "rotateX(90deg)", block).style.transformOrigin = "0 0";
    var lid = el("", W, H, "translate3d(0," + (-H / 2) + "px," + D + "px)", tilt);
    lid.style.transformOrigin = "0 50%";
    var lidIn = el("", W, H, "", lid);
    el("f page l", W, H, "rotateY(180deg)", lidIn);
    el("f cover", W, H, "translateZ(" + D + "px)", lidIn);
    el("edge", W, D, "translateY(" + H + "px) rotateX(90deg)", lidIn).style.transformOrigin = "0 0";
    el("edge h", D, H, "translateX(" + W + "px) rotateY(-90deg)", lidIn).style.transformOrigin = "0 0";
    el("edge", W, D, "rotateX(90deg)", lidIn).style.transformOrigin = "0 0";

    var weich = "cubic-bezier(.45,0,.2,1)", raus = "cubic-bezier(.2,.8,.2,1)", bam = "cubic-bezier(.3,1.5,.5,1)";
    function at(e, kf, start, dauer, easing, fill) { return e.animate(kf, { duration: dauer, delay: start, easing: easing || weich, fill: fill || "both" }); }
    function p(x, y, s) { return "translate3d(" + x + "px," + y + "px,0) scale(" + s + ")"; }

    // 1) Buch erscheint stehend (geschlossen, Cover zu uns)  0–700
    var standX = sx - W / 2, standY = SH * .42;
    at(pos, [{ transform: p(standX, standY + SH * .12, .55), opacity: 0 }, { transform: p(standX, standY, 1), opacity: 1 }], 0, 700, raus);
    // 2) Buch legt sich hin  750–1600
    at(tilt, [{ transform: "rotateX(0deg)" }, { transform: "rotateX(70deg)", offset: .82 }, { transform: "rotateX(64deg)" }], 750, 850, weich);
    // 3) Buch schlägt auf  1650–2550 und wandert dabei zur Mitte
    at(lid, [{ transform: "translate3d(0," + (-H / 2) + "px," + D + "px) rotateY(0deg)" },
             { transform: "translate3d(0," + (-H / 2) + "px," + D + "px) rotateY(-180deg)" }], 1650, 900, "cubic-bezier(.55,0,.25,1)");
    at(pos, [{ transform: p(standX, standY, 1) }, { transform: p(standX, sy - H * .12, 1), offset: .4 },
             { transform: p(sx, sy - H * .12, 1.05) }], 750, 1850, weich, "forwards");
    // 4) Licht aus dem offenen Buch, das 3D-Buch geht in die Buchseiten des Logos über  2350–3200
    at(glow, [{ opacity: 0, transform: "scale(.4) translateY(25%)" }, { opacity: 1, transform: "scale(.9) translateY(12%)", offset: .4 },
              { opacity: .25, transform: "scale(1.1) translateY(0)" }], 2350, 900, "ease-out");
    at(pos, [{ opacity: 1, filter: "brightness(1)" }, { opacity: 0, filter: "brightness(2.2)" }], 2600, 450, "ease-in", "forwards");
    [[3, "100% 100%"], [4, "0 100%"], [5, "50% 100%"]].forEach(function (a) {
      imgs[a[0]].style.transformOrigin = a[1];
      at(imgs[a[0]], [{ transform: "scale(.25,.1)", opacity: 0 }, { opacity: 1, offset: .3 }, { transform: "none", opacity: 1 }], 2550, 650, raus);
    });
    // 5) Bam, bam, bam: 7, 4 und 0 steigen nacheinander aus dem Buch  3050 / 3450 / 3850
    [[0, 3050], [1, 3450], [2, 3850]].forEach(function (a) {
      var t = T[a[0]], cx = (t[1] + t[3] / 2) / 100 * SW, cy = (t[2] + t[4] / 2) / 100 * SH;
      at(imgs[a[0]], [{ transform: "translate3d(" + (sx - cx) + "px," + (sy - cy) + "px,0) scale(.12) rotateX(-80deg)", opacity: 0 },
                      { opacity: 1, offset: .25 }, { transform: "none", opacity: 1 }], a[1], 620, bam);
      stage.animate([{ transform: "none" }, { transform: "translateY(1.2%) scale(1.012)", offset: .3 }, { transform: "none" }],
        { duration: 260, delay: a[1] + 330, easing: "ease-out" });
      glow.animate([{ opacity: .25 }, { opacity: .75, offset: .3 }, { opacity: .25 }], { duration: 500, delay: a[1] + 300, fill: "forwards" });
    });
    // 6) PUBLISHING klappt Buchstabe für Buchstabe hoch  4300–4950
    for (var k = 9; k < 19; k++) {
      at(imgs[k], [{ transform: "translateY(45%) rotateX(-95deg)", opacity: 0 }, { opacity: 1, offset: .35 }, { transform: "none", opacity: 1 }],
        4300 + (k - 9) * 55, 600, raus);
    }
    // 7) Linie wächst von der Mitte nach außen, die Marke fällt hinein  4750
    imgs[6].style.transformOrigin = "100% 50%"; imgs[7].style.transformOrigin = "0 50%";
    [6, 7].forEach(function (k) { at(imgs[k], [{ transform: "scaleX(0)", opacity: 0 }, { opacity: 1, offset: .2 }, { transform: "none", opacity: 1 }], 4800, 600, raus); });
    at(imgs[8], [{ transform: "translateY(-260%)", opacity: 0 }, { opacity: 1, offset: .3 }, { transform: "translateY(18%)", offset: .75 },
                 { transform: "none", opacity: 1 }], 4750, 550, "ease-out");
    // 8) Einrasten: Ruck und goldenes Aufleuchten  5250
    stage.animate([{ transform: "none" }, { transform: "scale(1.035)", offset: .35 }, { transform: "none" }],
      { duration: 520, delay: 5250, easing: "cubic-bezier(.3,0,.2,1)" });
    glow.animate([{ opacity: .25, transform: "scale(.8)" }, { opacity: 1, transform: "scale(1.05)", offset: .3 }, { opacity: 0, transform: "scale(1.3)" }],
      { duration: 1100, delay: 5250, easing: "ease-out", fill: "forwards" });
    setTimeout(aufraeumen, 5900);
    } catch (e) { notfall(); }  // ein Fehler mitten in der Animation darf die Startseite nicht hängen lassen
  });
})();
