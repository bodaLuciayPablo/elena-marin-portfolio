/* Elena Marín — portfolio · interacciones */
(() => {
  const en = document.documentElement.lang === 'en';
  /* ---------- Menú móvil ---------- */
  const botonMenu = document.querySelector('.cabecera_menu');
  const menu = document.getElementById('menu-movil');
  const cerrar = menu?.querySelector('.menu-movil_cerrar');

  const abrirMenu = () => {
    menu.hidden = false;
    botonMenu.setAttribute('aria-expanded', 'true');
    document.body.classList.add('menu-abierto');
    cerrar.focus();
  };
  const cerrarMenu = () => {
    menu.hidden = true;
    botonMenu.setAttribute('aria-expanded', 'false');
    document.body.classList.remove('menu-abierto');
    botonMenu.focus();
  };
  botonMenu?.addEventListener('click', abrirMenu);
  cerrar?.addEventListener('click', cerrarMenu);
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && menu && !menu.hidden) cerrarMenu();
  });
  window.matchMedia('(min-width: 1024px)').addEventListener('change', (e) => {
    if (e.matches && menu && !menu.hidden) cerrarMenu();
  });

  /* Marca la página actual en cabecera y menú */
  const actual = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.cabecera_nav a, .menu-movil_enlace').forEach((a) => {
    if (a.getAttribute('href') === actual) a.setAttribute('aria-current', 'page');
  });

  /* ---------- Carruseles (destacados y series del Lab) ---------- */
  document.querySelectorAll('.destacados, [data-serie]').forEach((seccion) => {
    const pista = seccion.querySelector('[data-carrusel]');
    const contador = seccion.querySelector('[data-contador]');
    const anterior = seccion.querySelector('[data-anterior]');
    const siguiente = seccion.querySelector('[data-siguiente]');
    if (!pista) return;
    const tarjetas = [...pista.children];
    const dos = (n) => String(n).padStart(2, '0');

    const paso = () => {
      const gap = parseFloat(getComputedStyle(pista).columnGap) || 0;
      return tarjetas[0].getBoundingClientRect().width + gap;
    };
    const actualizar = () => {
      const i = Math.round(pista.scrollLeft / paso());
      if (contador) contador.textContent = `${dos(Math.min(i + 1, tarjetas.length))} / ${dos(tarjetas.length)}`;
      const max = pista.scrollWidth - pista.clientWidth - 2;
      if (anterior) anterior.disabled = pista.scrollLeft <= 2;
      if (siguiente) siguiente.disabled = pista.scrollLeft >= max;
    };
    anterior?.addEventListener('click', () => pista.scrollBy({ left: -paso(), behavior: 'smooth' }));
    siguiente?.addEventListener('click', () => pista.scrollBy({ left: paso(), behavior: 'smooth' }));
    pista.addEventListener('scroll', () => requestAnimationFrame(actualizar), { passive: true });
    window.addEventListener('resize', actualizar);
    actualizar();
  });

  /* ---------- Filtros de Proyectos ---------- */
  const filtros = document.querySelector('[data-filtros]');
  if (filtros) {
    const pestanas = [...filtros.querySelectorAll('[data-filtro]')];
    const tarjetas = [...document.querySelectorAll('[data-rejilla] .tarjeta')];
    const vacio = document.querySelector('[data-vacio]');
    const contador = document.querySelector('[data-contador-proyectos]');
    let actual = 0;

    const aplicar = (i) => {
      actual = (i + pestanas.length) % pestanas.length;
      const filtro = pestanas[actual].dataset.filtro;
      pestanas.forEach((p, k) => p.setAttribute('aria-pressed', String(k === actual)));
      let visibles = 0;
      tarjetas.forEach((t) => {
        const ver = filtro === 'todo' || t.dataset.categoria === filtro;
        t.hidden = !ver;
        if (ver) visibles++;
      });
      if (vacio) vacio.hidden = visibles > 0;
      const palabra = en ? 'project' : 'proyecto';
      if (contador) contador.textContent = `${String(visibles).padStart(2, '0')} ${palabra}${visibles === 1 ? '' : 's'}`;
      try {
        const url = new URL(location.href);
        if (filtro === 'todo') url.searchParams.delete('filtro'); else url.searchParams.set('filtro', filtro);
        history.replaceState(null, '', url);
      } catch { /* abierto como archivo en algunos navegadores */ }
    };

    pestanas.forEach((p, k) => p.addEventListener('click', () => aplicar(k)));
    filtros.querySelector('[data-filtro-anterior]')?.addEventListener('click', () => aplicar(actual - 1));
    filtros.querySelector('[data-filtro-siguiente]')?.addEventListener('click', () => aplicar(actual + 1));

    const inicial = new URLSearchParams(location.search).get('filtro');
    const k = pestanas.findIndex((p) => p.dataset.filtro === inicial);
    aplicar(k > -1 ? k : 0);
  }

  /* ---------- Copiar email ---------- */
  document.querySelectorAll('[data-copiar]').forEach((boton) => {
    const original = boton.textContent;
    boton.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(boton.dataset.copiar);
        boton.textContent = en ? 'Copied' : 'Copiado';
      } catch {
        boton.textContent = en ? 'Copy it by hand' : 'Cópialo a mano';
      }
      setTimeout(() => { boton.textContent = original; }, 1800);
    });
  });
})();
