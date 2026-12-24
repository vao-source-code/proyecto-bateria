# Bitácora de Investigación Verificada — ElectroCharge (`@electrocharge.ar`)

- **Fecha de relevamiento**: 2026-12-15
- **Regla aplicada**: Cero alucinación — solo hechos verificados con fuente y fecha. Ninguna métrica estimada ni inventada.

---

## 1. Presencia Propia de ElectroCharge

| Canal | Estado Verificado | Fuente y Fecha |
| --- | --- | --- |
| **Sitio Web** (`electrocharge.ar` / `electrocharge.com.ar`) | **Canal ausente — Oportunidad prioritaria**. Al probar `https://electrocharge.com.ar` y `https://electrocharge.ar` vía HTTP/DNS, ambos devuelven error de resolución (`Name or service not known`). En búsqueda web aparece registro histórico del dominio `electrocharge.com.ar` en NIC.ar, sin sitio comercial operativo indexado en CABA. | Lectura HTTP directa (`curl`/Python) + Búsqueda Web (`2026-12-15`) |
| **Instagram** (`https://www.instagram.com/electrocharge.ar/`) | **Pendiente de verificación manual (IG bloqueado sin login)**. URL confirmada por el usuario; la búsqueda pública `site:instagram.com/electrocharge.ar` no devuelve métricas de seguidores, cantidad de posts ni bio legible sin iniciar sesión. | Aporte Manual del Usuario + Búsqueda Web (`2026-12-15`) |
| **Google Maps** | **Canal ausente — Oportunidad prioritaria**. No aparece ficha comercial posicionada ni reseñas públicas para ElectroCharge en CABA en búsquedas de marca y rubro. | Búsqueda Web (`2026-12-15`) |

---

## 2. Contexto Verificado del Mercado Local (CABA — Instalaciones EV/PHEV)

Hallazgos verificados sobre la demanda y requisitos en la Ciudad Autónoma de Buenos Aires (`Búsqueda Web`, `2026-12-15`):
- **Normativa y seguridad**: Las instalaciones en CABA deben ajustarse a la reglamentación de la **AEA (Asociación Electrotécnica Argentina)** y ser ejecutadas por **electricista matriculado**, con circuito dedicado desde tablero, protecciones (diferencial tipo A o superior + térmica calibrada, habitual 32A para 7.4 kW) y puesta a tierra verificada.
- **Dolor crítico en CABA (Propiedad Horizontal / Consorcios)**: En edificios está prohibido enchufar a tomas de uso común; se requiere solicitud formal al administrador/consejo, informe técnico, trazado prolijo desde el medidor individual hasta la cochera y notificación al seguro del edificio.
- **Diferencial técnico valorado**: Dispositivos de **balanceo de carga dinámico** para evitar que salte la térmica general de la vivienda/edificio.

---

## 3. Benchmark Local Real (3 Competidores en CABA / Argentina)

### Competidor 1: Electronec (`https://electronec.com.ar`)
- **Fuente**: Lectura HTTP directa + Búsqueda Web (`2026-12-15`).
- **Sitio Web**: Activo (`HTTP 200`, stack Next.js).
  - *Title*: `"Electricistas Matriculados en CABA | Urgencias 24hs | Electronec"`.
  - *Meta description*: `"Electricistas matriculados en CABA. Urgencias eléctricas las 24hs, todos los días: cortes de luz, cortocircuitos y tableros. Instalaciones y certificado de puesta a tierra. Presupuesto sin cargo."`
  - *Conversión*: Botón/enlace de **WhatsApp activo** y etiqueta de **Google Ads** detectada en el HTML (`AW-18057554977`).
- **Propuesta EV verificada**: Instalación residencial y comercial de cargadores en CABA y GBA (incluyendo equipos inteligentes como Ohme), electricistas matriculados bajo normativa AEA, asesoramiento para hogares, consorcios y flotas.
- **Instagram / Google Maps**: Presencia en Google Maps como servicio de ingeniería/instalación eléctrica en CABA y contenido educativo sobre Wallbox en redes *(sin métricas exactas relevadas)*.
- **Diferencial observable**: Captan intención de búsqueda directa en Google (SEO + Google Ads) apalancándose en la credibilidad de **electricistas matriculados + normativa AEA + presupuesto sin cargo por WhatsApp**.

### Competidor 2: E-Chargers Argentina (`https://echargers.ar`)
- **Fuente**: Lectura HTTP directa + Búsqueda Web (`2026-12-15`).
- **Sitio Web**: Activo (`HTTP 200`).
  - *Title*: `"EChargers Argentina"`.
  - *Meta description*: `"Cargadores para autos eléctricos e híbridos enchufables en Argentina. Soluciones de carga AC y DC, asesoramiento especializado e instalación"`.
  - *Conversión*: Botón/enlace de **WhatsApp activo**.
- **Propuesta verificada**: Venta de cargadores residenciales, comerciales, portátiles y de carga rápida (AC/DC) + asesoramiento especializado e instalación.
- **Diferencial observable**: Combinan exactamente el mismo modelo dual (venta de equipos + instalación) con posicionamiento 100% enfocado en nicho EV/PHEV y contacto inmediato por WhatsApp.

### Competidor 3: Chargebox Net (`https://chargeboxnet.com` / `@chargeboxnet`)
- **Fuente**: Lectura HTTP directa + Búsqueda Web (`2026-12-15`).
- **Sitio Web**: Activo (`HTTP 200`).
  - *Title*: `"Inicio | Chargebox"`.
  - *Meta description*: `"Soluciones integrales para tu camino hacia la movilidad eléctrica, somos la red de carga más grande de Argentina."`
  - *Conversión*: Botón/enlace de **WhatsApp activo**.
- **Propuesta verificada**: Red de carga pública/semi-pública más extensa de Argentina (+100 puntos en shoppings, supermercados, estaciones de servicio, hoteles y parkings en CABA y el país) + guías sobre carga en edificios/consorcios.
- **Instagram**: Canal activo (`@chargeboxnet`) comunicando nuevos puntos de carga, interoperabilidad y educación sobre electromovilidad *(métricas exactas no relevadas sin login)*.
- **Diferencial observable**: Construyen autoridad de marca educando al usuario sobre movilidad eléctrica y consorcios.

---

## 4. Registro de Hechos vs. Inferencias

- **Hechos**: ElectroCharge no tiene sitio web operativo en `electrocharge.ar` ni `electrocharge.com.ar`, no aparece posicionado en Google Maps en CABA y los 3 competidores directos relevados tienen sitio web activo (`HTTP 200`) con botón de WhatsApp y foco explícito en CABA/Argentina.
- **Inferencia comercial**: Toda persona en CABA que busca en Google cómo instalar un cargador en su casa o edificio hoy termina contactando a competidores como Electronec o E-Chargers; activar Web + Google Maps + embudo a WhatsApp representa la oportunidad de captura de demanda más rápida para ElectroCharge.
