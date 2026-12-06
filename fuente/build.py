import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import re
from plantilla import pagina as _pagina, cta, FLECHA, FLECHA_IZQ, FLECHA_EXT
FLECHA_EXT_BLANCA = '<img class="icono icono-externa icono-externa--blanca" src="assets/img/flecha-externa.svg" alt="">'
from i18n import EN, IGUAL

PAGINAS = ["index", "proyectos", "proyecto-museo", "proyecto-tregua", "proyecto-changemakers", "proyecto-ainhoa", "sobre-mi", "lab", "contacto", "aviso-legal", "proyecto-marcos-ana"]
FALTAN = set()


def traducir(html):
    def tr(t):
        k = t.strip()
        if not k or not re.search(r"[A-Za-zÁÉÍÓÚáéíóúñ¿]", k) or k in ("ES", "EN"):
            return t
        if k in EN:
            return t.replace(k, EN[k])
        if k not in IGUAL:
            FALTAN.add(k)
        return t
    html = html.replace('<html lang="es">', '<html lang="en">')
    html = re.sub(r">([^<>]+)<", lambda m: ">" + tr(m.group(1)) + "<", html)
    html = re.sub(r'((?:alt|aria-label|content)=")([^"]+)(")', lambda m: m.group(1) + tr(m.group(2)) + m.group(3), html)
    # enlaces internos -> versión inglesa (menos el selector de idioma)
    html = re.sub(r'(?<!data-idioma="es" )href="(' + "|".join(PAGINAS) + r')\.html', r'href="\1-en.html', html)
    html = html.replace('lang="es" aria-current="true">ES', 'lang="es">ES').replace('lang="en">EN', 'lang="en" aria-current="true">EN')
    return html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "web")
IMG = "assets/img"


def escribir(nombre, html):
    open(os.path.join(OUT, nombre), "w").write(html)
    open(os.path.join(OUT, nombre.replace(".html", "-en.html")), "w").write(traducir(html))
    print("ok", nombre, "+ en")


import atexit
atexit.register(lambda: print("SIN TRADUCIR:", sorted(FALTAN)))


# ---------------------------------------------------------------- HOME
home_main = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "home_main.html")).read()
escribir("index.html", _pagina("Elena Marín — Diseñadora gráfica_Madrid", "", home_main, slug="index.html"))


# ---------------------------------------------------------------- PROYECTOS
PROYECTOS = [
    dict(slug="proyecto-changemakers.html", titulo="Changemakers Day 2026", meta="Ashoka España_2026",
         cat="identidad", etiqueta="Identidad", img="changemakers.jpg", zoom=False,
         alt="Banner del Changemakers Day 2026 con la ilustración de Madrid"),
    dict(slug="proyecto-museo.html", titulo="Museo de Ciencias Naturales", meta="Exposición temporal_2026",
         cat="identidad", etiqueta="Identidad", img="museo.jpg", zoom=False,
         alt="Lona de la exposición «Curiosidad por naturaleza» en la fachada del museo"),
    dict(slug="proyecto-tregua.html", titulo="Tregua", meta="Cliente_2026", cat="editorial", etiqueta="Editorial",
         img="tregua.jpg", zoom=False, alt="Dos ejemplares de la revista Tregua"),
    dict(slug="proyecto-marcos-ana.html", titulo="Artículo Marcos Ana", meta="LABASAD_2026", cat="editorial", etiqueta="Editorial",
         img="marcos-ana.jpg", zoom=False, alt="Revista abierta por el artículo sobre Marcos Ana"),
    dict(slug="proyecto-ainhoa.html", titulo="Ainhoa Agüera", meta="Estilista de moda_2026", cat="web", etiqueta="Web",
         img="ainhoa-principal.jpg", zoom=False, alt="Captura de la web de Ainhoa Agüera"),
]


def tarjeta(p):
    return f'''
        <a class="tarjeta" href="{p['slug']}" data-categoria="{p['cat']}">
          <div class="tarjeta_imagen">
            <img class="tarjeta_foto" src="{IMG}/{p['img']}" alt="{p['alt']}" loading="lazy">
            <span class="etiqueta">{p['etiqueta']}</span>
          </div>
          <div class="tarjeta_contenido">
            <div class="tarjeta_textos">
              <h2 class="tarjeta_titulo">{p['titulo']}</h2>
              <p class="mono gris">{p['meta']}</p>
            </div>
            <span class="boton-flecha">{FLECHA}</span>
          </div>
        </a>'''


proyectos_main = f'''  <main>
    <section class="titulo-pagina contenedor">
      <div class="titulo-pagina_fila">
        <h1 class="display">Proyectos</h1>
        <span class="mono gris titulo-pagina_contador" data-contador-proyectos>05 proyectos</span>
      </div>
      <p class="entradilla titulo-pagina_intro">Identidades, diseño editorial, webs y gráfica para eventos, ordenadas por disciplina y año.</p>
      <div class="filtros" role="toolbar" aria-label="Filtrar por disciplina" data-filtros>
        <button class="filtros_flecha" type="button" data-filtro-anterior aria-label="Filtro anterior">{FLECHA_IZQ}</button>
        <button class="filtros_pestana mono" type="button" data-filtro="todo" aria-pressed="true">Todo</button>
        <button class="filtros_pestana mono" type="button" data-filtro="identidad" aria-pressed="false">Identidad</button>
        <button class="filtros_pestana mono" type="button" data-filtro="editorial" aria-pressed="false">Editorial</button>
        <button class="filtros_pestana mono" type="button" data-filtro="web" aria-pressed="false">Web</button>
        <button class="filtros_flecha" type="button" data-filtro-siguiente aria-label="Filtro siguiente">{FLECHA}</button>
      </div>
    </section>

    <section class="seccion contenedor" aria-label="Listado de proyectos">
      <div class="rejilla-proyectos" data-rejilla>{''.join(tarjeta(p) for p in PROYECTOS)}
      </div>
      <p class="mono gris rejilla-vacia" data-vacio hidden>No hay proyectos en esta categoría todavía.</p>
    </section>
  </main>'''
escribir("proyectos.html", _pagina("Proyectos — Elena Marín", "proyectos.html", proyectos_main, slug="proyectos.html"))


# ---------------------------------------------------------------- FICHAS
def ficha(d):
    enlace = ""
    if d.get("web"):
        enlace = "\n          " + cta(d["web_texto"], d["web"], extra=' target="_blank" rel="noopener"', icono=FLECHA_EXT_BLANCA)
    video = ""
    if d.get("video"):
        video = f'''
    <div class="contenedor ficha_video">
      <video src="assets/video/{d['video']}.mp4" poster="assets/video/{d['video']}-poster.jpg" autoplay muted loop playsinline aria-label="{d['video_alt']}"></video>
    </div>
'''
    pareja = "" if d.get("sin_pareja") else f'''      <div class="galeria_pareja">
        <img src="{IMG}/{d['img']}-detalle-1.jpg" alt="{d['alts'][2]}" loading="lazy">
        <img src="{IMG}/{d['img']}-detalle-2.jpg" alt="{d['alts'][3]}" loading="lazy">
      </div>'''
    if d.get("extra"):
        pareja += "".join(f'''
      <div class="galeria_pareja">
        <img src="{IMG}/{a}" alt="{aa}" loading="lazy">
        <img src="{IMG}/{b}" alt="{bb}" loading="lazy">
      </div>''' for (a, aa), (b, bb) in d["extra"])
    if d.get("galeria"):
        partes = []
        for item in d["galeria"]:
            if item[0] == "ancha":
                partes.append(f'      <img class="galeria_ancha" src="{IMG}/{item[1]}" alt="{item[2]}" loading="lazy">')
            else:
                imgs = "".join(f'\n        <img src="{IMG}/{f}" alt="{a}" loading="lazy">' for f, a in item[1])
                partes.append(f'      <div class="galeria_fila galeria_fila--{len(item[1])}">{imgs}\n      </div>')
        galeria_custom = '    <section class="seccion contenedor galeria galeria--libre" aria-label="Galería">\n' + "\n".join(partes) + "\n    </section>"
    libre = (" galeria--libre" if d.get("libre") else "") + (" galeria--capturas" if d.get("capturas") else "")
    capturas = " ficha_principal--captura" if d.get("capturas") else ""
    if not d.get("galeria"):
        galeria_custom = f'''    <section class="seccion contenedor galeria{libre}" aria-label="Galería">
      <img class="galeria_ancha" src="{IMG}/{d['img']}-lona.jpg" alt="{d['alts'][1]}" loading="lazy">
{pareja}
      <img class="galeria_aplicacion" src="{IMG}/{d['img']}-aplicacion.jpg" alt="{d['alts'][4]}" loading="lazy">
    </section>'''
    filas = "".join(f'''
            <div class="fila-dato"><dt class="gris">{k}</dt><dd>{v}</dd></div>''' for k, v in d["datos"])
    return f'''  <main class="ficha">
    <nav class="contenedor ficha_migas" aria-label="Migas de pan">
      <a class="boton-flecha" href="proyectos.html" aria-label="Volver a proyectos">{FLECHA_IZQ}</a>
      <span class="mono gris">Proyectos / {d['etiqueta']}</span>
    </nav>

    <header class="contenedor ficha_cabecera">
      <div class="ficha_titulo">
        <span class="etiqueta etiqueta--grande">{d['etiqueta']}</span>
        <h1 class="h1">{d['titulo']}</h1>
      </div>
      <dl class="ficha_datos mono">{filas}
      </dl>
    </header>

    <div class="contenedor ficha_principal{capturas}">
      <img src="{IMG}/{d['img']}-principal.jpg" alt="{d['alts'][0]}">
    </div>

    <section class="seccion contenedor" aria-labelledby="t-sobre">
      <div class="rejilla">
        <h2 class="mono ficha_etiqueta-col" id="t-sobre">Sobre el proyecto</h2>
        <div class="ficha_texto">
          <p class="h4">{d['entradilla']}</p>
          <p class="parrafo">{d['parrafo']}</p>{enlace}
        </div>
      </div>
    </section>
{video}
{galeria_custom}

    <a class="siguiente" href="{d['sig_href']}">
      <span class="contenedor siguiente_interior">
        <span class="mono gris">Siguiente proyecto</span>
        <span class="siguiente_fila">
          <span class="h2">{d['sig']}</span>
          <span class="boton-flecha boton-flecha--lima">{FLECHA}</span>
        </span>
      </span>
    </a>
  </main>'''


museo = dict(
    etiqueta="Identidad", titulo="Museo de Ciencias Naturales", img="museo",
    datos=[("Cliente", "Museo de Ciencias Naturales"), ("Año", "2026"),
           ("Disciplina", "Identidad visual_Cartelería"), ("Formato", "Cartelería, lonas y redes")],
    entradilla="Identidad gráfica para «Curiosidad por naturaleza», una exposición temporal del Museo de Ciencias Naturales.",
    parrafo="Unas formas orgánicas recortan a los animales del archivo fotográfico y se repiten en cartelería, lonas y redes. El verde sobre negro hace que la pieza se reconozca de lejos, también en la calle.",
    alts=["Lona de la exposición en la fachada del museo", "Aplicación en móvil y banderola de calle",
          "Mupi con un camaleón", "Mupi con un dinosaurio", "Catálogos de la exposición con una cebra en portada"],
    video="museo-logo", video_alt="Animación del logotipo del museo",
    sig="Tregua", sig_href="proyecto-tregua.html")
tregua = dict(
    etiqueta="Editorial", titulo="Tregua", img="tregua",
    datos=[("Cliente", "Proyecto editorial_LABASAD"), ("Año", "2026"), ("Disciplina", "Diseño editorial_Revista")],
    entradilla="Diseño editorial y visual de «Tregua», una revista de fotografía contemplativa pensada como una pausa impresa frente a la prisa.",
    parrafo="El primer volumen, «El paisaje sin destino», reúne portfolios de fotógrafos emergentes. Maquetación de influencia suiza, márgenes generosos y una cabecera serif en blanco que se funde con la foto de portada. Cada número cambia el color del lomo y suma un encarte con un mapa plegable.",
    alts=["Doble página interior de Tregua", "Doble página con fotografías de bañistas",
          "Portada de Tregua con un chico saltando al agua", "Portada de Tregua con un paisaje rural",
          "Encarte con mapa plegable"],
    sig="Artículo Marcos Ana", sig_href="proyecto-marcos-ana.html")
marcos = dict(
    etiqueta="Editorial", titulo="Artículo Marcos Ana", img="marcos-ana",
    datos=[("Cliente", "Proyecto editorial_LABASAD"), ("Año", "2026"),
           ("Disciplina", "Diseño editorial_Maquetación"), ("Formato", "Revista, 8 páginas")],
    entradilla="Maquetación de «23 años en las cárceles de Franco», un reportaje de Javier Rodríguez Godoy sobre el poeta Fernando Macarro, conocido como Marcos Ana.",
    parrafo="Un azul profundo unifica todo el artículo: las fotografías de archivo van en monotono, el nombre manuscrito de Marcos Ana hace de cabecera en la portada y las citas destacadas en itálica marcan el ritmo de la lectura.",
    alts=["Portada de la revista con el retrato de Marcos Ana", "Doble página interior con fotografías de archivo",
          "Portada del artículo", "Doble página con la cita sobre un cielo con pájaros",
          "Doble página sobre la colaboración con el PCE"],
    sig="Ainhoa Agüera", sig_href="proyecto-ainhoa.html")
changemakers = dict(
    etiqueta="Identidad", titulo="Changemakers Day 2026", img="changemakers", libre=True, sin_pareja=True,
    galeria=[
        ("ancha", "changemakers-lona.jpg", "Banner del evento con la ilustración de Madrid"),
        ("ancha", "changemakers-aplicacion.jpg", "Foto de grupo en el escenario del Auditorio con la pantalla del evento detrás"),
    ],
    datos=[("Cliente", "Ashoka España"), ("Año", "2026"),
           ("Disciplina", "Identidad visual_Ilustración"), ("Formato", "Vinilo, presentación y redes")],
    entradilla="Identidad gráfica para el Changemakers Day 2026, la gala de los 20 años de Ashoka en el Auditorio del Museo Reina Sofía.",
    parrafo="Una ilustración con edificios de Madrid (las torres KIO, el Palacio de Cibeles, el Oso y el Madroño) sobre el azul oscuro de Ashoka. El sistema se aplicó al vinilo de la puerta de cristal del Auditorio, a la presentación en pantalla y a los carruseles para redes.",
    alts=["Vinilo del Changemakers Day en la puerta del Auditorio, con el público entrando",
          "Banner del evento con la ilustración de Madrid", "", "",
          "Foto de grupo en el escenario del Auditorio con la pantalla del evento detrás"],
    sig="Museo de Ciencias Naturales", sig_href="proyecto-museo.html")
ainhoa = dict(
    etiqueta="Web", titulo="Ainhoa Agüera", img="ainhoa", capturas=True,
    datos=[("Cliente", "Ainhoa Agüera"), ("Año", "2026"),
           ("Disciplina", "Diseño web_Desarrollo"), ("Formato", "Web responsive")],
    entradilla="Web portfolio para Ainhoa Agüera, estilista de moda y artista multidisciplinar.",
    parrafo="Diseño y desarrollo a medida: una portada en tres columnas, secciones de estilismo, set design y obra personal en rejilla, y vídeos integrados. Lleva un gestor de contenidos para que Ainhoa suba sus fotos sin depender de nadie ni pagar una plataforma.",
    web="https://ainhoaaguera.com", web_texto="Visitar la web",
    alts=["Portada de la web de Ainhoa Agüera en escritorio", "Sección de obra personal en escritorio",
          "Obra personal en móvil", "Sección de set design en móvil",
          "Tres pantallas de la web en móvil: portada, estilismo y set design"],
    sig="Changemakers Day 2026", sig_href="proyecto-changemakers.html")
escribir("proyecto-changemakers.html", _pagina("Changemakers Day 2026 — Elena Marín", "proyectos.html", ficha(changemakers), slug="proyecto-changemakers.html"))
escribir("proyecto-ainhoa.html", _pagina("Ainhoa Agüera — Elena Marín", "proyectos.html", ficha(ainhoa), slug="proyecto-ainhoa.html"))
escribir("proyecto-museo.html", _pagina("Museo de Ciencias Naturales — Elena Marín", "proyectos.html", ficha(museo), slug="proyecto-museo.html"))
escribir("proyecto-tregua.html", _pagina("Tregua — Elena Marín", "proyectos.html", ficha(tregua), slug="proyecto-tregua.html"))
escribir("proyecto-marcos-ana.html", _pagina("Artículo Marcos Ana — Elena Marín", "proyectos.html", ficha(marcos), slug="proyecto-marcos-ana.html"))


# ---------------------------------------------------------------- SOBRE MÍ
def disciplina(n, t, txt, href):
    return f'''
        <a class="fila-disciplina" href="{href}">
          <span class="fila-disciplina_titulo"><span class="mono gris">{n}</span><span class="h4">{t}</span></span>
          <span class="parrafo fila-disciplina_texto">{txt}</span>
          <span class="boton-flecha">{FLECHA}</span>
        </a>'''


def tray(anyo, t, sub):
    return f'''
          <div class="fila-trayectoria">
            <span class="mono gris">{anyo}</span>
            <div><p class="h4">{t}</p><p class="mono gris">{sub}</p></div>
          </div>'''


ICONO_DESCARGA = '<img class="icono icono-descarga" src="assets/img/icono-descargar.svg" alt="">'
sobre_main = f'''  <main>
    <section class="titulo-pagina titulo-pagina--corto contenedor">
      <h1 class="display">Sobre mí</h1>
    </section>

    <section class="seccion contenedor" aria-labelledby="t-bio">
      <div class="rejilla bio">
        <figure class="retrato">
          <img src="{IMG}/retrato.jpg" alt="Retrato de Elena Marín Triviño">
        </figure>
        <div class="bio_texto">
          <div class="encabezado-seccion">
            <h2 class="mono" id="t-bio">Bio y enfoque</h2>
            <span class="mono gris">Madrid, España</span>
          </div>
          <p class="h3">Diseño gráfico cultural y con impacto social, desde Madrid.</p>
          <p class="entradilla">Soy Elena Marín Triviño, diseñadora gráfica. Vengo de Bellas Artes y de la documentación, y eso se nota en cómo trabajo: primero ordeno y clasifico, luego diseño. Hago identidad visual, diseño editorial y dirección de arte, sobre todo para proyectos culturales.</p>
        </div>
      </div>
    </section>

    <section class="seccion contenedor" aria-labelledby="t-tray">
      <div class="rejilla">
        <h2 class="mono ficha_etiqueta-col" id="t-tray">Trayectoria y formación</h2>
        <div class="trayectoria">{tray("2026", "Comunicación digital", "Ashoka España_Prácticas")}{tray("2026", "Diseñadora gráfica", "wearebold_Freelance")}{tray("2025–26", "Máster en Diseño Gráfico y Entornos Digitales", "LABASAD")}{tray("2023–24", "Técnica de archivo", "Fundación Telefónica")}{tray("2023", "Documentalista", "Fundación Ramón Menéndez Pidal")}{tray("2022–23", "Máster en Documentación Fotográfica", "Universidad Complutense de Madrid")}{tray("2018–22", "Grado en Bellas Artes", "Universidad Complutense de Madrid")}
          <div class="trayectoria_accion">
            {cta("Descargar CV", "assets/cv/CV_Elena_Marin.pdf", icono=ICONO_DESCARGA, extra=' download')}
          </div>
        </div>
      </div>
    </section>
  </main>'''
escribir("sobre-mi.html", _pagina("Sobre mí — Elena Marín", "sobre-mi.html", sobre_main, slug="sobre-mi.html"))


# ---------------------------------------------------------------- LAB
def serie(id_, titulo, piezas, tipo):
    items = "".join(f'''
          <figure class="pieza pieza--{tipo}">
            <div class="pieza_imagen"><img src="{IMG}/{src}" alt="{alt}" loading="lazy"></div>
            <figcaption class="mono">{cap}</figcaption>
          </figure>''' for src, cap, alt in piezas)
    n = len(piezas)
    return f'''
    <section class="seccion serie" id="{id_}" aria-labelledby="t-{id_}" data-serie>
      <div class="contenedor">
        <div class="encabezado-seccion encabezado-seccion--serie">
          <h2 class="h3" id="t-{id_}">{titulo}</h2>
          <div class="encabezado-seccion_derecha">
            <span class="mono gris" data-contador>01 / {n:02d}</span>
            <div class="flechas" data-flechas>
              <button class="boton-flecha" type="button" data-anterior aria-label="Anterior">{FLECHA_IZQ}</button>
              <button class="boton-flecha" type="button" data-siguiente aria-label="Siguiente">{FLECHA}</button>
            </div>
          </div>
        </div>
      </div>
      <div class="carrusel carrusel--serie carrusel--{id_}" data-carrusel>{items}
      </div>
    </section>'''


libros = [("lab-libros-1.jpg", "me da tanto miedo morirme que me quiero morir_2021", "Libro de artista abierto con dibujos"),
          ("lab-libros-2.jpg", "las imágenes se mueren tu no_2021", "Libro de artista con fotografías"),
          ("lab-libros-3.jpg", "me da tanto miedo morirme que me quiero morir_cubiertas", "Cubiertas rosas del libro de artista"),
          ("lab-libros-4.jpg", "las imágenes se mueren tu no_interior", "Interior del libro de artista")]
dibujo = [(f"lab-dibujo-{i}.jpg", "Dibujo", "Dibujo") for i in range(1, 9)]
grabado = [("lab-grabado-1.jpg", "El penúltimo beso_2021", "Grabado de dos figuras besándose"),
           ("lab-grabado-2.jpg", "Grabado", "Grabado"), ("lab-grabado-3.jpg", "Grabado", "Grabado")]

lab_main = f'''  <main>
    <section class="titulo-pagina contenedor">
      <div class="titulo-pagina_fila">
        <h1 class="display">Lab / Archivo</h1>
        <span class="mono gris titulo-pagina_contador">03 series</span>
      </div>
      <p class="entradilla titulo-pagina_intro">Lo que hago cuando nadie me lo encarga: libros de artista, dibujo y grabado. Piezas en proceso, ordenadas como un archivo.</p>
    </section>
{serie("libros-de-artista", "Libros de artista", libros, "cubre")}{serie("dibujo", "Dibujo", dibujo, "contiene")}{serie("grabado", "Grabado", grabado, "contiene")}
  </main>'''
escribir("lab.html", _pagina("Lab / Archivo — Elena Marín", "lab.html", lab_main, slug="lab.html"))


# ---------------------------------------------------------------- CONTACTO
contacto_main = f'''  <main>
    <section class="titulo-pagina contenedor">
      <h1 class="display">Contacto</h1>
      <p class="entradilla titulo-pagina_intro">Cuéntame tu proyecto: una identidad, una cubierta, una web o una colaboración. Respondo en un par de días.</p>
    </section>

    <section class="seccion contenedor">
      <div class="rejilla contacto">
        <div class="panel-contacto panel-email">
          <div class="panel-contacto_pestana"><span class="mono">Email</span></div>
          <div class="panel-email_contenido">
            <p class="h2 panel-email_correo">elenam969@gmail.com</p>
            <div class="panel-email_acciones">
              <button class="boton boton--blanco" type="button" data-copiar="elenam969@gmail.com">Copiar</button>
              <a class="boton boton--lima" href="mailto:elenam969@gmail.com">Abrir correo</a>
            </div>
          </div>
        </div>
        <div class="contacto_lateral">
          <div class="encabezado-seccion">
            <h2 class="mono">Redes</h2>
            <span class="mono gris">02</span>
          </div>
          <a class="fila-enlace" href="https://www.instagram.com/elenamarinmari/" target="_blank" rel="noopener"><span class="h4">Instagram</span><span class="boton-flecha">{FLECHA_EXT}</span></a>
          <a class="fila-enlace" href="https://www.linkedin.com/in/elena-mar%C3%ADn-trivi%C3%B1o-993654151/" target="_blank" rel="noopener"><span class="h4">LinkedIn</span><span class="boton-flecha">{FLECHA_EXT}</span></a>
          <div class="contacto_ubicacion">
            <p class="mono">Madrid, España</p>
            <span class="etiqueta etiqueta--grande etiqueta--lima">Disponible para encargos</span>
          </div>
        </div>
      </div>
    </section>
  </main>'''
escribir("contacto.html", _pagina("Contacto — Elena Marín", "contacto.html", contacto_main, slug="contacto.html"))


# ---------- Aviso legal ----------
import legal
open(os.path.join(OUT, "aviso-legal.html"), "w").write(_pagina("Aviso legal — Elena Marín", "", legal.ES, slug="aviso-legal.html"))
open(os.path.join(OUT, "aviso-legal-en.html"), "w").write(traducir(_pagina("Legal notice — Elena Marín", "", legal.EN, slug="aviso-legal.html")))
print("ok aviso-legal + en")
