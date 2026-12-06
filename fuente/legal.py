# Página de aviso legal y privacidad (ES y EN escritas a mano)
SEC = lambda t, ps: f'''        <div class="legal_bloque">
          <h2 class="mono legal_titulo">{t}</h2>
          {"".join(f"<p>{p}</p>" for p in ps)}
        </div>
'''
def cuerpo(titulo, intro, bloques, fecha):
    return f'''  <main>
    <section class="titulo-pagina contenedor">
      <h1 class="display">{titulo}</h1>
      <p class="entradilla titulo-pagina_intro">{intro}</p>
    </section>

    <section class="seccion contenedor">
      <div class="legal">
{"".join(SEC(t, ps) for t, ps in bloques)}        <p class="mono legal_fecha">{fecha}</p>
      </div>
    </section>
  </main>
'''
MAIL = '<a href="mailto:elenam969@gmail.com">elenam969@gmail.com</a>'
ES = cuerpo("Aviso legal", "Quién está detrás de esta web y qué pasa con tus datos cuando la visitas o me escribes.", [
 ("Titular", ["Esta web es de Elena Marín Triviño, diseñadora gráfica en Madrid (España).",
              f"Contacto: {MAIL}<br>Web: elenamarinstudio.com"]),
 ("Propiedad intelectual", ["Los diseños, imágenes y textos de esta web son de Elena Marín Triviño, salvo que se indique otra cosa. No se pueden copiar, reproducir ni usar sin permiso.",
              "Los proyectos de clientes se muestran como parte del portfolio. Sus marcas y logotipos pertenecen a sus titulares."]),
 ("Privacidad", ["Esta web no tiene formularios ni registro de usuarios, y no usa herramientas de analítica ni de publicidad.",
              "Si me escribes por email, uso tus datos (nombre, correo y lo que me cuentes) solo para responderte y, si sale, para gestionar el encargo. No los cedo a nadie y los guardo mientras dure la conversación o la relación profesional.",
              f"Puedes pedir en cualquier momento acceder a tus datos, corregirlos o borrarlos, u oponerte a su uso, escribiendo a {MAIL}. Si crees que no se han tratado bien, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es)."]),
 ("Servicios externos y cookies", ["La web está alojada en Cloudflare, que registra datos técnicos de las visitas (como la dirección IP) por seguridad.",
              "Las tipografías se cargan desde Google Fonts, así que tu navegador se conecta a servidores de Google, que reciben tu dirección IP.",
              "Esta web no instala cookies propias. Cloudflare puede usar alguna cookie técnica necesaria para proteger el sitio.",
              "Los enlaces a Instagram y LinkedIn llevan a servicios con sus propias políticas de privacidad."]),
], "Última actualización_diciembre 2026")
EN = cuerpo("Legal notice", "Who runs this website and what happens to your data when you visit it or write to me.", [
 ("Owner", ["This website belongs to Elena Marín Triviño, graphic designer based in Madrid (Spain).",
            f"Contact: {MAIL}<br>Web: elenamarinstudio.com"]),
 ("Intellectual property", ["The designs, images and texts on this website belong to Elena Marín Triviño unless stated otherwise. They may not be copied, reproduced or used without permission.",
            "Client projects are shown as part of the portfolio. Their brands and logos belong to their owners."]),
 ("Privacy", ["This website has no forms or user accounts, and uses no analytics or advertising tools.",
            "If you email me, I use your data (name, email address and whatever you tell me) only to reply and, if it goes ahead, to manage the commission. I don't share it with anyone and keep it for as long as the conversation or the working relationship lasts.",
            f"You can ask at any time to access, correct or delete your data, or object to its use, by writing to {MAIL}. If you think it has not been handled properly, you can complain to the Spanish Data Protection Agency (aepd.es)."]),
 ("External services and cookies", ["The website is hosted on Cloudflare, which logs technical data about visits (such as the IP address) for security.",
            "Fonts are loaded from Google Fonts, so your browser connects to Google's servers, which receive your IP address.",
            "This website sets no cookies of its own. Cloudflare may use a technical cookie needed to protect the site.",
            "The Instagram and LinkedIn links lead to services with their own privacy policies."]),
], "Last updated_December 2026")
