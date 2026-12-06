"""Generador de las páginas estáticas del portfolio (cabecera, menú y pie comunes)."""

FLECHA = '<img class="icono icono-flecha" src="assets/img/flecha-der.svg" alt="">'
FLECHA_IZQ = '<img class="icono icono-flecha-izq" src="assets/img/flecha-izq.svg" alt="">'
FLECHA_EXT = '<img class="icono icono-externa" src="assets/img/flecha-externa.svg" alt="">'


def cta(texto, href, variante="negro", icono=FLECHA, extra=""):
    return (f'<a class="boton-cta boton-cta--{variante}" href="{href}"{extra}>'
            f'<span class="boton-cta_texto">{texto}</span>'
            f'<span class="boton-cta_flecha">{icono}</span></a>')


def pagina(titulo, activo, main, slug="index.html", descripcion="Identidad visual, diseño editorial y dirección de arte desde Madrid."):
    def nav(href, texto):
        cur = ' aria-current="page"' if href == activo else ''
        return f'<a class="cabecera_celda mono" href="{href}"{cur}>{texto}</a>'

    def nav_movil(href, texto):
        cur = ' aria-current="page"' if href == activo else ''
        return (f'<a class="menu-movil_enlace" href="{href}"{cur}>{texto} '
                f'<img class="icono icono-siguiente" src="assets/img/icono-siguiente-blanco.svg" alt=""></a>')

    slug_en = slug.replace(".html", "-en.html")
    idioma = (f'<a data-idioma="es" href="{slug}" lang="es" aria-current="true">ES</a>'
              f'<span aria-hidden="true">/</span>'
              f'<a data-idioma="en" href="{slug_en}" lang="en">EN</a>')

    secciones = [("proyectos.html", "Proyectos"), ("sobre-mi.html", "Sobre mí"),
                 ("lab.html", "Lab / Archivo"), ("contacto.html", "Contacto")]

    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titulo}</title>
  <meta name="description" content="{descripcion}">
  <link rel="icon" href="favicon.svg?v=2" type="image/svg+xml">
  <link rel="icon" href="favicon-32.png?v=2" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="apple-touch-icon.png?v=2">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Mono&family=Poppins:wght@300&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/estilos.css">
</head>
<body>

  <!-- ============ CABECERA ============ -->
  <header class="cabecera">
    <a class="cabecera_celda cabecera_logo" href="index.html" aria-label="Elena Marín, inicio">
      <span class="cabecera_logotipo cabecera_logotipo--completo" aria-hidden="true">elena_marín</span><span class="cabecera_logotipo cabecera_simbolo" aria-hidden="true">e_</span>
    </a>
    <div class="cabecera_celda cabecera_descriptor" aria-hidden="true"></div>
    <nav class="cabecera_nav" aria-label="Principal">
      {''.join(nav(h, t) for h, t in secciones)}
    </nav>
    <div class="cabecera_celda cabecera_idioma idioma mono">{idioma}</div>
    <div class="cabecera_celda cabecera_espacio" aria-hidden="true"></div>
    <button class="cabecera_celda cabecera_menu" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu-movil">
      <img src="assets/img/icono-menu.svg" alt="" width="19.5" height="9.5">
    </button>
  </header>

  <!-- ============ MENÚ MÓVIL ============ -->
  <div class="menu-movil" id="menu-movil" hidden>
    <div class="menu-movil_barra">
      <span class="visualmente-oculto">Menú</span>
      <button class="menu-movil_cerrar" type="button" aria-label="Cerrar menú">
        <img src="assets/img/icono-cerrar.svg" alt="" width="16.12" height="16.12">
      </button>
    </div>
    <nav aria-label="Menú móvil">
      {''.join(nav_movil(h, t) for h, t in secciones)}
    </nav>
    <div class="menu-movil_pie">
      <a class="mono" href="mailto:elenam969@gmail.com">elenam969@gmail.com</a>
      <div class="idioma mono">{idioma}</div>
    </div>
  </div>

{main}

  <!-- ============ PIE DE PÁGINA ============ -->
  <footer class="pie">
    <div class="contenedor">
      <div class="pie_columnas">
        <p class="entradilla pie_lema">Identidad visual, diseño editorial y dirección de arte desde Madrid.</p>
        <div class="pie_col mono">
          <p class="gris">Secciones</p>
          <a href="proyectos.html">Proyectos</a>
          <a href="sobre-mi.html">Sobre mí</a>
          <a href="lab.html">Lab / Archivo</a>
          <a href="contacto.html">Contacto</a>
        </div>
        <div class="pie_col mono">
          <p class="gris">Contacto</p>
          <a href="mailto:elenam969@gmail.com">Email</a>
          <a href="https://www.instagram.com/elenamarinmari/" target="_blank" rel="noopener">Instagram</a>
          <a href="https://www.linkedin.com/in/elena-mar%C3%ADn-trivi%C3%B1o-993654151/" target="_blank" rel="noopener">LinkedIn</a>
        </div>
        <div class="pie_col pie_col--estudio mono">
          <p class="gris">Estudio</p>
          <p>Madrid, España</p>
          <p>Disponible para encargos</p>
          <a class="sin-subrayado" href="mailto:elenam969@gmail.com">elenam969@gmail.com</a>
        </div>
      </div>
      <div class="pie_legal mono gris">
        <a class="sin-subrayado" href="aviso-legal.html">Aviso legal_Privacidad</a>
        <span>© 2026</span>
      </div>
      <p class="logo-pie">elena_marín</p>
    </div>
  </footer>

  <script src="assets/js/main.js"></script>
</body>
</html>
'''
