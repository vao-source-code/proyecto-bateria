---
name: auditoria-empresa-ar
description: >-
  Ejecuta una investigación real sin API keys (Playwright MCP, Chrome DevTools
  MCP, búsqueda web y relevamiento manual asistido para IG/Google Maps), audita
  una empresa en 5 ejes (1 a 10) sin alucinar métricas y genera un diagnóstico
  comercial con 3 opciones de presupuesto adaptadas al mercado argentino (fines
  de 2026). Usar cuando el usuario pase datos básicos de una empresa (nombre,
  web, Instagram, Google Maps o rubro) para auditarla o armar una propuesta.
---

# Auditoría Digital y Propuesta Comercial (Mercado Argentino — Sin API Keys)

Este skill define el flujo punta a punta para transformar los datos básicos de una empresa en un diagnóstico respaldado por evidencia real y una propuesta comercial lista para presentar, **sin depender de servicios pagos ni API keys**.

## Requisitos Previos y Reglas Vinculadas

Antes de iniciar, leer y aplicar sin excepción:
- [01-research-anti-hallucination.mdc](../../../.cursor/rules/01-research-anti-hallucination.mdc)
- [02-audit-framework.mdc](../../../.cursor/rules/02-audit-framework.mdc)
- [03-pricing-proposal-ar.mdc](../../../.cursor/rules/03-pricing-proposal-ar.mdc)
- Plantilla de salida: [plantilla-diagnostico-propuesta.md](./resources/plantilla-diagnostico-propuesta.md)

---

## Paso 1: Crear la Carpeta de Trabajo Persistente

Generar un `slug` limpio en minúsculas (ej. `panaderia-la-esquina-rosario`) y crear `clientes/<slug>/01-investigacion-y-planificacion/` (copiando la estructura base desde `clientes/_plantilla/`) con:
1. `brief-input.md`: volcar los datos que dio el usuario (nombre, rubro, ciudad/zona, web, Instagram, Google Maps, tamaño estimado y cualquier dato o captura manual que ya haya aportado).
2. `01-investigacion-raw.md`: bitácora donde se guardan **exclusivamente hechos verificados** con su fuente (`Playwright`, `Chrome DevTools`, `Búsqueda Web`, `Aporte Manual`) y fecha.

---

## Paso 2: Investigación Real (100% Gratis / Modo Híbrido Manual)

### 2.1 Sitio Web (Playwright MCP + Chrome DevTools MCP)
- **Si tiene web**:
  1. Usar **Playwright MCP** (o `curl`/inspección directa si Playwright no está activo) para recorrer Home, Servicios/Productos, Nosotros y Contacto y extraer copy real, titulares (H1/H2), propuesta de valor y CTAs.
  2. Revisar visualmente en desktop y mobile (`390x844`):
     - Qué se ve en el primer pantallazo (*above the fold*).
     - Si el botón de WhatsApp / contacto funciona y es visible sin scroll excesivo.
     - Legibilidad, menú móvil, imágenes rotas y claridad del formulario.
  3. *(Si está activo)* Usar **Chrome DevTools MCP** para detectar errores en consola, requests fallidos (4xx/5xx) y problemas obvios de carga.
- **Si NO tiene web** (confirmado tras buscar su marca):
  - Registrar: `Sitio Web: Canal ausente — Oportunidad prioritaria`.

### 2.2 Instagram y Google Maps (Relevamiento Directo + Manual Asistido)
1. **Revisar primero qué ya pasó el usuario** en el chat o en `brief-input.md` (texto o capturas de pantalla: si el usuario comparte screenshots de IG o Google Maps, leerlos directamente).
2. **Intentar verificación pública** mediante búsqueda web y/o **Playwright MCP** (Google Maps público, snippets de Instagram, perfiles públicos).
3. **Si Instagram pide login o faltan reseñas de Google Maps**:
   - Pedirle al usuario un relevamiento manual rápido (toma 2 minutos) o que pegue 2–3 capturas de pantalla con:
     - **Instagram**: seguidores, posts, bio, link en bio, fecha del último post y cuántos Reels vs. placas hay en los últimos 9–12 posteos.
     - **Google Maps**: puntaje (ej. 4.6), cantidad de reseñas, si responden comentarios y 2–3 quejas o elogios repetidos.
   - Si el usuario prefiere avanzar sin esos datos, marcar el campo como **`Pendiente de verificación manual`** y nunca inventar números.
4. Si un canal directamente no existe, marcarlo como **`Canal ausente — Oportunidad prioritaria`**.

### 2.3 Benchmark de 2 a 3 Competidores Locales
- Buscar 2 a 3 competidores directos en la misma ciudad/zona y rubro mediante búsqueda web y Playwright MCP.
- Registrar para cada competidor: web (sí/no + qué hacen bien), Instagram (si es visible), Google Maps (puntaje/reseñas si aparece en búsqueda) y diferencial observable.

Volcar todos los resultados verificados en `clientes/<slug>/01-investigacion-y-planificacion/01-investigacion-raw.md` antes de pasar al Paso 3.

---

## Paso 3: Auditoría en 5 Ejes (Matriz 1 a 10)

Con base **únicamente** en `01-investigacion-raw.md`, puntuar del 1 al 10 (o 0/10 si el canal está ausente):
1. **Identidad / Logo**
2. **Web & Conversión**
3. **Instagram / Contenido / Reels**
4. **Reputación Local (Google Maps)**
5. **Consistencia Visual**

Luego redactar:
- **Top 3 Fugas de Clientes Hoy** (evidencia real → impacto comercial → solución).
- **Quick Wins (7 Días)** (3 a 5 mejoras rápidas y concretas).
- **Plan Recomendado 30–90 Días** (Días 1–30, 31–60, 61–90).

---

## Paso 4: Cotización y Propuesta Comercial (3 Niveles)

1. Clasificar a la empresa en **Chico / Emprendedor (-20%)**, **PyME (Base)** o **Empresa Grande (+40%)** y justificar en 1 línea según evidencia real.
2. Seleccionar la referencia de precios de `03-pricing-proposal-ar.mdc` (Mercado Competitivo vs. Tarifarios ARDG/Tarifario.org).
3. Armar exactamente **3 opciones**:
   - **Opción 1 — Esencial**
   - **Opción 2 — Crecimiento (Recomendada)**
   - **Opción 3 — Integral**
4. Verificar que **cada opción** explicite:
   - Inversión única (ARS/USD) y/o abono mensual (ARS).
   - **Qué INCLUYE** (cantidades exactas de piezas, secciones, reels, historias).
   - **Qué NO INCLUYE** (pauta en Meta/Google Ads, dominio `.com.ar` ~$8.500/año, hosting ~$5.000–$20.000/mes, jornadas de filmación presencial, etc.).

---

## Paso 5: Generar Entregable Final y Verificar

1. Guardar el documento final en `clientes/<slug>/01-investigacion-y-planificacion/02-auditoria-y-propuesta.md` siguiendo [plantilla-diagnostico-propuesta.md](./resources/plantilla-diagnostico-propuesta.md). (Si el usuario solicita entregable en PDF, PPTX o Excel, usar los skills `pdf`, `pptx` o `xlsx` y guardarlo en esa misma carpeta).
2. **Checklist de validación antes de responder al usuario**:
   - [ ] ¿Todos los números y hallazgos del informe existen en `01-investigacion-raw.md`?
   - [ ] ¿Los canales inexistentes dicen explícitamente `Canal ausente — Oportunidad prioritaria`?
   - [ ] ¿Están puntuados los 5 ejes sobre 10 y calculado el promedio?
   - [ ] ¿Incluye Top 3 fugas, Quick Wins (7 días) y Plan 30–90 días?
   - [ ] ¿Incluye las 3 opciones de presupuesto (Esencial / Crecimiento / Integral) con Qué incluye y Qué NO incluye?
