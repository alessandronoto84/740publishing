/* 740 Publishing: 3D-Intro des Logos auf der Startseite.
   Die Teile des Logos (7, 4, 0, Buchseiten, Schriftzug, Linie) fliegen aus den Ecken des Bildschirms herein und setzen
   sich zum Logo zusammen. Danach wird das echte Logo-Bild eingeblendet und die Teile verschwinden.
   Läuft einmal pro Browser-Sitzung; bei „Bewegung reduzieren“ gar nicht (gesteuert über die Klasse intro3d am <html>). */
(function () {
  var root = document.documentElement;
  if (!root.classList.contains("intro3d")) return;
  var box = document.querySelector(".hero .logobox");
  var logo = box && box.querySelector(".logo");
  if (!box || !logo || !box.animate) { root.classList.remove("intro3d"); return; }

  // Lage der Teile in Prozent des Logos (987 × 761 px), aus logo.png ausgeschnitten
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
  function aufraeumen() {
    if (fertig) return; fertig = true;
    root.classList.add("intro3d-da");
    setTimeout(function () {
      logo.style.animation = "none"; logo.style.opacity = "1"; logo.style.transform = "none";
      root.classList.remove("intro3d", "intro3d-da");
      hold.parentNode.insertBefore(box, hold); hold.remove();
    }, 700);
  }
  // Notbremse: Laden die Teile nicht schnell genug, kommt das Logo ganz normal
  var bremse = setTimeout(function () { if (!fertig) { fertig = true; hold.parentNode.insertBefore(box, hold); hold.remove(); root.classList.remove("intro3d"); } }, 2500);

  Promise.all(imgs.map(function (i) { return i.decode ? i.decode().catch(function () {}) : Promise.resolve(); })).then(function () {
    if (fertig) return; clearTimeout(bremse);
    var vw = innerWidth, vh = innerHeight, r = stage.getBoundingClientRect(), weit = Math.max(vw, vh);
    var ecke = { tl: [-.08 * vw, -.1 * vh], tr: [1.08 * vw, -.1 * vh], bl: [-.08 * vw, 1.1 * vh], br: [1.08 * vw, 1.1 * vh] };
    var flug = "cubic-bezier(.25,.9,.35,1)";
    function von(i, wo, dreh, start, dauer) {
      var t = T[i], cx = r.left + (t[1] + t[3] / 2) / 100 * r.width, cy = r.top + (t[2] + t[4] / 2) / 100 * r.height;
      var dx = wo[0] - cx, dy = wo[1] - cy;
      imgs[i].animate([
        { transform: "translate3d(" + dx + "px," + dy + "px," + (-.35 * weit) + "px) " + dreh + " scale(1.5)", opacity: 0 },
        { opacity: 1, offset: .18 },
        { transform: "none", opacity: 1 }
      ], { duration: dauer, delay: start, easing: flug, fill: "both" });
    }
    // Ziffern und Buch: je eine Ecke
    von(0, ecke.tl, "rotateX(35deg) rotateY(-80deg) rotateZ(-30deg)", 0, 1400);
    von(2, ecke.tr, "rotateX(35deg) rotateY(80deg) rotateZ(30deg)", 90, 1400);
    von(3, ecke.bl, "rotateX(-60deg) rotateY(-50deg) rotateZ(20deg)", 180, 1350);
    von(4, ecke.br, "rotateX(-60deg) rotateY(50deg) rotateZ(-20deg)", 230, 1350);
    // Die 4 kommt aus der Tiefe genau in die Mitte und dreht sich dabei einmal
    imgs[1].animate([
      { transform: "translate3d(0," + (-.15 * vh) + "px," + (-2.2 * weit) + "px) rotateY(360deg) rotateX(25deg)", opacity: 0 },
      { opacity: 1, offset: .3 },
      { transform: "none", opacity: 1 }
    ], { duration: 1300, delay: 160, easing: flug, fill: "both" });
    // Buchrücken steigt von unten auf
    imgs[5].animate([{ transform: "translate3d(0," + (.6 * vh) + "px,-200px) rotateX(-75deg)", opacity: 0 }, { opacity: 1, offset: .25 },
      { transform: "none", opacity: 1 }], { duration: 1100, delay: 330, easing: flug, fill: "both" });
    // PUBLISHING: Buchstaben klappen nacheinander hoch
    for (var k = 9; k < 19; k++) {
      imgs[k].animate([{ transform: "translateY(40%) rotateX(-95deg)", opacity: 0 }, { opacity: 1, offset: .35 }, { transform: "none", opacity: 1 }],
        { duration: 700, delay: 760 + (k - 9) * 45, easing: flug, fill: "both" });
    }
    // Linie wächst von der Mitte nach außen, die Marke fällt hinein
    imgs[6].style.transformOrigin = "100% 50%"; imgs[7].style.transformOrigin = "0 50%";
    [6, 7].forEach(function (k) { imgs[k].animate([{ transform: "scaleX(0)", opacity: 0 }, { opacity: 1, offset: .2 }, { transform: "none", opacity: 1 }],
      { duration: 650, delay: 1150, easing: flug, fill: "both" }); });
    imgs[8].animate([{ transform: "translateY(-260%)", opacity: 0 }, { opacity: 1, offset: .3 }, { transform: "translateY(18%)", offset: .75 },
      { transform: "none", opacity: 1 }], { duration: 600, delay: 1080, easing: "ease-out", fill: "both" });
    // Einrasten: kurzer Ruck und goldenes Aufleuchten
    stage.animate([{ transform: "scale(1)" }, { transform: "scale(1.035)", offset: .35 }, { transform: "scale(1)" }],
      { duration: 520, delay: 1520, easing: "cubic-bezier(.3,0,.2,1)" });
    glow.animate([{ opacity: 0, transform: "scale(.6)" }, { opacity: 1, transform: "scale(1)", offset: .3 }, { opacity: 0, transform: "scale(1.25)" }],
      { duration: 1100, delay: 1520, easing: "ease-out", fill: "both" });
    setTimeout(aufraeumen, 2200);
  });
})();
