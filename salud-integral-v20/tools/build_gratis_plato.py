#!/usr/bin/env python3
"""Genera la versión gratuita de Mi Plato Inteligente a partir de dist/plato-prueba/.

  dist/mi-plato-gratis/            aplicación gratuita (español) + todos sus archivos
  dist/en/my-smart-plate-free/     solo index.html (inglés); usa los archivos de /mi-plato-gratis/

Uso (desde salud-integral-v20/): python3 tools/build_gratis_plato.py dist
Volver a ejecutarlo cada vez que cambie dist/plato-prueba/.
"""
import json, os, re, shutil, sys

DIST = sys.argv[1]
SRC = os.path.join(DIST, "plato-prueba")
OUT = os.path.join(DIST, "mi-plato-gratis")
OUT_EN = os.path.join(DIST, "en", "my-smart-plate-free")

# 36 platos: 4 por cocina (1 desayuno, 1 sin ingredientes de origen animal declarados, 1 con carne o ave, 1 más).
PLATOS_GRATIS = [
    "huevos-revueltos-vegetales", "tortillas-maiz-frijoles-aguacate", "picadillo-chayote", "casado-costarricense",
    "avena-canela-manzana", "tacos-frijoles", "mexicano-pozole", "bowl-frijoles-negros-maiz",
    "batido-bowl-mango-coco", "ensalada-tropical-mango-aguacate", "arroz-coco-frijoles", "ensalada-pina-pollo",
    "huevos-tomate-espinaca", "ensalada-pollo", "americano-bbq-ribs", "salmon-plancha-esparragos",
    "frittata-vegetales", "ensalada-arroz-italiana", "espagueti-integral-vegetales", "crema-tomate-albahaca",
    "omelette-vegetales", "ensalada-mediterranea-garbanzos", "albondigas-res-tomate", "ensalada-pepino-tomate",
    "chilla-garbanzo", "ensalada-kachumber", "paneer-vegetales", "curry-garbanzos-coco",
    "tortilla-huevo-vegetales-china", "sopa-huevo-maiz", "bok-choy-hongos", "brocoli-ajo-arroz",
    "sopa-miso-tofu", "yasai-itame", "sushi-pescado", "onigiri-vegetales",
]
# Fotos de platos que la interfaz usa como ilustración (no son propuestas).
FOTOS_INTERFAZ = ["avena-frutas-nueces", "casado-costarricense", "sopa-pollo-vegetales", "ensalada-pollo"]


def rep(s, old, new, count=1):
    n = s.count(old)
    if n != count:
        raise SystemExit("No se encontró exactamente %d vez: %r (hay %d)" % (count, old[:90], n))
    return s.replace(old, new)


def leer(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def escribir(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


# ---------- Carpeta limpia ----------
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, "img", "platos"))
for f in ["armador.js", "reglas.js", "ingredientes.js"]:
    shutil.copy2(os.path.join(SRC, f), OUT)
for sub in os.listdir(os.path.join(SRC, "img")):
    if sub != "platos" and os.path.isdir(os.path.join(SRC, "img", sub)):
        shutil.copytree(os.path.join(SRC, "img", sub), os.path.join(OUT, "img", sub))
for f in os.listdir(os.path.join(SRC, "img")):
    p = os.path.join(SRC, "img", f)
    if os.path.isfile(p) and not f.startswith(("icon-app-v2-", "favicon-app-v2-")) or f == "favicon-app-v2-48.png":
        shutil.copy2(p, os.path.join(OUT, "img", f))
for pid in sorted(set(PLATOS_GRATIS + FOTOS_INTERFAZ)):
    shutil.copy2(os.path.join(SRC, "img", "platos", pid + ".webp"), os.path.join(OUT, "img", "platos"))

# ---------- Datos reducidos: solo los 36 platos y sus recetas ----------
platos = leer(os.path.join(SRC, "platos.js"))
lineas = []
for ln in platos.splitlines():
    m = re.match(r'\s*\["([a-z0-9-]+)"', ln)
    if m and m.group(1) not in PLATOS_GRATIS:
        continue
    lineas.append(ln)
platos = "\n".join(lineas) + "\n"
platos = re.sub(r',(\s*\]\s*;)', r'\1', platos)  # quita la coma final si el último plato se eliminó
escribir(os.path.join(OUT, "platos.js"), platos)
assert len(re.findall(r'^\s*\["', platos, re.M)) == len(PLATOS_GRATIS), "faltan platos en platos.js"

recetas = leer(os.path.join(SRC, "recetas.js"))
i = recetas.index("const RECETAS = ") + len("const RECETAS = ")
j = recetas.rindex("}") + 1
datos = json.loads(recetas[i:j])
faltan = [p for p in PLATOS_GRATIS if p not in datos]
assert not faltan, faltan
reducido = {k: datos[k] for k in PLATOS_GRATIS}
escribir(os.path.join(OUT, "recetas.js"), recetas[:i] + json.dumps(reducido, ensure_ascii=False, separators=(",", ":")) + recetas[j:])

# ---------- index.html ----------
s = leer(os.path.join(SRC, "index.html"))
s = rep(s, '<meta name="robots" content="noindex, nofollow">\n', '')
s = rep(s, '<title>Mi Plato Inteligente</title>', '<title>Mi Plato Inteligente — versión gratuita</title>\n<meta name="description" content="Pruebe gratis Mi Plato Inteligente: recetas adaptadas a su salud, sus alergias y lo que tiene en casa.">')
s = rep(s, '<link rel="manifest" id="manifestlink" href="manifest.webmanifest">\n', '')
s = rep(s, '<link rel="apple-touch-icon" sizes="180x180" href="img/icon-app-v2-180.png">\n', '')
s = rep(s, '<meta name="apple-mobile-web-app-capable" content="yes">\n', '')
s = rep(s, '<meta name="apple-mobile-web-app-status-bar-style" content="default">\n', '')
s = re.sub(r'<meta name="apple-mobile-web-app-title"[^>]*>\n', '', s)

s = rep(s, '  var KEY = "mpi-v1";',
        '  var KEY = "mpi-gratis-v1";\n'
        '  /* Versión gratuita: 1 perfil, 36 platos, solo «Mi comida de hoy», sin IA y sin instalar. El idioma lo da la dirección. */\n'
        '  var GRATIS = true, LANG_PAG = location.pathname.indexOf("/en/") === 0 ? "en" : "es";\n'
        '  var URL_GRATIS = { es: "/mi-plato-gratis/", en: "/en/my-smart-plate-free/" }, URL_COMPLETA = { es: "/mi-plato-inteligente/", en: "/en/my-smart-plate/" };\n'
        '  var URL_PAYPAL = "https://www.paypal.com/ncp/payment/SNT9G9HCGJ5XU", URL_ACCESO = { es: "/mi-plato-inteligente/acceso/", en: "/en/my-smart-plate/access/" };')
s = rep(s, '  var MAXPERF = 5;', '  var MAXPERF = 1;')
s = rep(s, '      if (fa.mode !== "plan") fa.mode = "hoy";', '      fa.mode = "hoy";')

# Textos de privacidad sin la IA
s = rep(s, 'priv: "Sus respuestas se guardan solo en este dispositivo. Las propuestas se arman aquí mismo; solo si usted pulsa «Receta más personalizada (con IA)» se envían a un servicio de inteligencia artificial.",',
        'priv: "Sus respuestas se guardan solo en este dispositivo. Las propuestas se arman aquí mismo y no se envían a ningún servicio.",')
s = rep(s, 'priv: "Your answers are saved only on this device. Suggestions are built right here; only if you press “More personalized recipe (with AI)” are they sent to an artificial intelligence service.",',
        'priv: "Your answers are saved only on this device. Suggestions are built right here and are not sent to any service.",')

# Rutas: «plan» (siete días) lleva a la pantalla de la versión completa
s = rep(s, '"plan", "consejos"], Object.keys(ENT));', '"plan", "consejos", "completa"], Object.keys(ENT));')
s = rep(s, 'return ROUTES.indexOf(h) > -1 ? h : "inicio"; }', 'if (h === "plan") return "completa"; return ROUTES.indexOf(h) > -1 ? h : "inicio"; }')
s = rep(s, 'var html = r === "inicio" ? viewInicio()', 'var html = r === "completa" ? viewCompleta() : r === "inicio" ? viewInicio()')
s = rep(s, '    if (act === "modo") {', '    if (act === "modo" && id === "plan") { e.preventDefault(); location.hash = "#completa"; return; }\n    if (act === "modo") {')

# Inicio: aviso de versión gratuita y etiqueta en «Organizar mis siete días»
s = rep(s, """big("hl", "inicio-meal-prep.webp", "calendario.svg", x.c2, x.c2p, "plan")""",
        """big("hl", "inicio-meal-prep.webp", "calendario.svg", x.c2, x.c2p, "plan").replace('<span class="tx">', '<span class="tx"><span class="badge-full">' + esc(tt("Versión completa", "Full version")) + '</span>')""")
s = rep(s, """    return '<div class="hero hc"><h2 id="vt" tabindex="-1">' + esc(x.h1) + '</h2><p class="lead">' + esc(x.h1p) + '</p></div>' +""",
        """    return '<div class="hero hc"><h2 id="vt" tabindex="-1">' + esc(x.h1) + '</h2><p class="lead">' + esc(x.h1p) + '</p></div>' + gratisAviso() +""")

# Sin instalación ni service worker
s = rep(s, '  function instalarHtml() {\n', '  function instalarHtml() {\n    if (GRATIS) return "";\n')
s = rep(s, '  if ("serviceWorker" in navigator) window.addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); });\n', '')

# Sin IA: en su lugar, una nota hacia la versión completa
s = rep(s, '  function iaBlock(act, key, store) {\n',
        '  function iaBlock(act, key, store) {\n'
        '    if (GRATIS) return \'<div class="iab"><p class="hint">\' + esc(tt("La receta más personalizada con IA está disponible en la versión completa.", "The more personalized AI recipe is available in the full version.")) + \' <a href="#completa">\' + esc(tt("Ver qué incluye", "See what it includes")) + \'</a></p></div>\';\n')

# Perfiles: uno solo; la tarjeta de «Nuevo perfil» invita a la versión completa
s = rep(s, """esc(tt("Seleccione un perfil o cree uno nuevo. Puede tener hasta " + MAXPERF + " perfiles.", "Select a profile or create a new one. You can have up to " + MAXPERF + " profiles."))""",
        """esc(tt("En la versión gratuita puede tener un perfil. La versión completa permite hasta 5.", "The free version has one profile. The full version allows up to 5."))""")
s = rep(s, """'</button></li>' : "";\n    return '<div class="hero hc"><h2 class="title" id="vt" tabindex="-1">' + esc(tt("¿Quién va a utilizar la aplicación?\"""",
        """'</button></li>' : perfilBloqueado();\n    return '<div class="hero hc"><h2 class="title" id="vt" tabindex="-1">' + esc(tt("¿Quién va a utilizar la aplicación?\"""")
s = rep(s, """(es ? "Perfiles (hasta " + MAXPERF + ")" : "Profiles (up to " + MAXPERF + ")")""", """(es ? "Perfil" : "Profile")""")
s = rep(s, """(es ? "Cada perfil guarda sus propias enfermedades, medicamentos y alergias. Elija quién va a usar la aplicación." : "Each profile keeps its own health conditions, medications and allergies. Choose who is using the app.")""",
        """(es ? "Su perfil guarda sus enfermedades, medicamentos y alergias. La versión completa permite hasta 5 perfiles." : "Your profile keeps your health conditions, medications and allergies. The full version allows up to 5 profiles.")""")

# Idioma: la dirección manda; ES/EN cambian de dirección
s = rep(s, '    if (lb) { S.lang = lb.getAttribute("data-lang"); save(); render(false); return; }',
        '    if (lb) { var nl = lb.getAttribute("data-lang"); if (nl !== LANG_PAG) { S.lang = nl; save(); location.href = URL_GRATIS[nl] + location.hash; return; } S.lang = nl; save(); render(false); return; }')
s = rep(s, '  load();\n  render(false);', '  load();\n  S.lang = LANG_PAG;\n  render(false);')
s = rep(s, '    document.title = x.logoAlt;', '    document.title = x.logoAlt + tt(" — versión gratuita", " — free version"); document.documentElement.lang = S.lang;')

# Funciones nuevas (antes de viewPerfiles)
NUEVAS = r'''  /* ---------- Versión gratuita ---------- */
  function gratisAviso() {
    return '<div class="gratis-aviso"><p><strong>' + esc(tt("Versión gratuita.", "Free version.")) + '</strong> ' +
      esc(tt("Incluye un perfil, 36 recetas de nueve cocinas y su comida de hoy.", "Includes one profile, 36 recipes from nine cuisines and your meal for today.")) + '</p>' +
      '<a class="btn btn-primary sm" href="#completa">' + esc(tt("Pasar a la versión completa", "Upgrade to the full version")) + ' ' + ARROW + '</a></div>';
  }
  function perfilBloqueado() {
    return '<li class="pcard pnew pbloq"><span class="av" style="width:128px;height:128px"><img src="img/perfil-anadir.webp" width="320" height="320" alt=""></span>' +
      '<h3><img src="img/icono-usuario-mas.svg" alt="">' + esc(tt("Hasta 5 perfiles", "Up to 5 profiles")) + '</h3><p class="hint">' + esc(tt("En la versión completa puede crear un perfil para cada persona de su hogar.", "In the full version you can create a profile for each person in your home.")) + '</p>' +
      '<a class="btn btn-ghost" href="#completa">' + esc(tt("Versión completa", "Full version")) + ' ' + ARROW + '</a></li>';
  }
  function viewCompleta() {
    var es = S.lang === "es";
    var items = es
      ? ["Hasta 5 perfiles, uno para cada persona de su hogar.", "Más de 200 recetas de nueve cocinas.", "El plan de siete días: desayuno, almuerzo y cena, con la lista de compras.", "La receta más personalizada con IA.", "Aplicación instalable en su computadora, tableta y teléfono, que funciona sin internet.", "Acceso de por vida en hasta 5 dispositivos, con un solo pago."]
      : ["Up to 5 profiles, one for each person in your home.", "More than 200 recipes from nine cuisines.", "The seven-day plan: breakfast, lunch and dinner, with the shopping list.", "The more personalized AI recipe.", "An installable app for your computer, tablet and phone that works offline.", "Lifetime access on up to 5 devices, with a single payment."];
    return '<div class="hero hc"><h2 class="title" id="vt" tabindex="-1">' + esc(tt("Disponible en la versión completa", "Available in the full version")) + '</h2>' +
      '<p class="lead">' + esc(tt("Su perfil se conserva: al activar la versión completa en este dispositivo no tendrá que escribirlo otra vez.", "Your profile is kept: when you activate the full version on this device, you will not have to enter it again.")) + '</p></div>' +
      '<div class="completa"><ul>' + items.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join("") + '</ul>' +
      '<p class="precio"><strong>US$39.99</strong> ' + esc(tt("pago único", "one-time payment")) + '</p>' +
      '<div class="cbtns"><a class="btn btn-primary" href="' + URL_PAYPAL + '" target="_blank" rel="noopener">' + esc(tt("Comprar con PayPal", "Buy with PayPal")) + ' ' + ARROW + '</a></div>' +
      '<p class="cpaso">' + esc(tt("Después de pagar, PayPal le lleva a la página para activar la versión completa en este dispositivo. Su perfil se conserva.", "After paying, PayPal takes you to the page to activate the full version on this device. Your profile is kept.")) + '</p>' +
      '<div class="cbtns"><a class="btn btn-ghost" href="#inicio">' + esc(tt("Seguir con la versión gratuita", "Keep using the free version")) + '</a>' +
      '<a class="btn btn-ghost" href="' + URL_COMPLETA[S.lang] + '">' + esc(tt("Ver todos los detalles", "See all the details")) + '</a></div>' +
      '<p class="cpaso"><a href="' + URL_ACCESO[S.lang] + '">' + esc(tt("¿Ya pagó? Active la versión completa en este dispositivo", "Already paid? Activate the full version on this device")) + '</a></p></div>';
  }
'''
s = rep(s, '  function viewPerfiles() {', NUEVAS + '  function viewPerfiles() {')

CSS = '''.gratis-aviso { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px 16px; background: #EEF3E6; border: 1.5px solid var(--line); border-radius: var(--r-md); padding: 12px 16px; margin: 0 0 18px; }
.gratis-aviso p { margin: 0; flex: 1 1 280px; }
.badge-full { display: inline-block; align-self: center; background: #C9A54A; color: #1d2a17; font-size: 13px; font-weight: 700; border-radius: 999px; padding: 3px 12px; margin-bottom: 6px; }
.completa { max-width: 640px; margin: 0 auto; background: var(--cream); border: 1.5px solid var(--line); border-radius: var(--r-md); padding: 18px 22px; }
.completa ul { margin: 0 0 12px; padding-left: 1.2rem; display: grid; gap: 6px; }
.completa .precio { font-size: 18px; margin: 0 0 14px; }
.cbtns { display: flex; flex-wrap: wrap; gap: 10px; justify-content: flex-end; }
.completa .cbtns + .cbtns { margin-top: 10px; }
.cpaso { font-size: 15px; margin: 10px 0 0; text-align: center; }
.cbtns .btn { flex: 1 1 220px; justify-content: center; text-align: center; }
'''
s = rep(s, '</style>', CSS + '</style>')

assert 'sw.js' not in s.replace('"sw.js"', ''), "quedó una referencia a sw.js"
escribir(os.path.join(OUT, "index.html"), s)

# ---------- Copia en inglés: mismo archivo con rutas absolutas hacia /mi-plato-gratis/ ----------
en = s
en = re.sub(r'(src|href)="(img/|[a-z]+\.js)', lambda m: m.group(1) + '="/mi-plato-gratis/' + m.group(2), en)
en = en.replace("'img/", "'/mi-plato-gratis/img/").replace('"img/', '"/mi-plato-gratis/img/').replace("url(img/", "url(/mi-plato-gratis/img/")
en = en.replace('<html lang="es"', '<html lang="en"')
en = en.replace('<title>Mi Plato Inteligente — versión gratuita</title>', '<title>My Smart Plate — free version</title>')
en = en.replace('content="Pruebe gratis Mi Plato Inteligente: recetas adaptadas a su salud, sus alergias y lo que tiene en casa."',
                'content="Try My Smart Plate for free: recipes adapted to your health, your allergies and what you have at home."')
assert "url(img/" not in en and not re.search(r'''["'](img/|platos\.js|recetas\.js|reglas\.js|armador\.js|ingredientes\.js)''', en), "quedó una ruta relativa en la copia en inglés"
escribir(os.path.join(OUT_EN, "index.html"), en)

tam = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(OUT) for f in fs)
print("Listo: %d platos, %.1f MB en mi-plato-gratis/, más en/my-smart-plate-free/index.html" % (len(PLATOS_GRATIS), tam / 1e6))
