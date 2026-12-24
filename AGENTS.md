# Sistema Integral de Agencia Digital por Cliente (Argentina)

Este repositorio organiza el flujo completo de trabajo por cliente bajo un **monorepo ordenado** con **skills, reglas y MCPs centralizados en la raíz** (100% gratuitos y sin API keys) y **3 áreas de entregables dentro de cada cliente** (`clientes/<slug>/`):

1. **`01-investigacion-y-planificacion/`** — Relevamiento real, auditoría 5 ejes, propuesta comercial AR y entregables (PDF / PPTX / XLSX).
2. **`02-diseno/`** — Sistema de diseño (`DESIGN.md`), identidad visual, piezas gráficas y video/Reels (Remotion).
3. **`03-web/`** — Landing page en **Angular** standalone con SEO técnico, AI-SEO (`llms.txt`), JSON-LD (`schema`) y prerenderizado estático.

---

## Mapa de Skills, Rules y MCPs por Área

| Área del Cliente | Reglas (`.cursor/rules/`) | Skills (`.agents/skills/`) | MCPs (`.cursor/mcp.json`) |
|---|---|---|---|
| **`01-investigacion-y-planificacion/`** | `01-research-anti-hallucination.mdc`<br>`02-audit-framework.mdc`<br>`03-pricing-proposal-ar.mdc` | `auditoria-empresa-ar`, `planning-with-files`, `pdf`, `pptx`, `xlsx` | `playwright`, `chrome-devtools` |
| **`02-diseno/`** | `04-design-and-brand.mdc` | `ui-ux-pro-max`, `brand-guidelines`, `remotion-best-practices` (y `remotion-*`) | `playwright` (revisión visual) |
| **`03-web/`** | `05-web-angular-landing.mdc` | `ui-ux-pro-max`, `seo-audit`, `ai-seo`, `schema`, `mobile-audit`, `owasp-audit`, `secrets-audit`, `dependency-audit`, `privacy-engineering` | `angular-cli`, `context7`, `playwright`, `chrome-devtools` |

---

## Reglas Obligatorias de Trabajo

### 1. Cuando se investiga, audita o cotiza una empresa (`01-investigacion-y-planificacion/`)
1. **Activar y seguir** `.agents/skills/auditoria-empresa-ar/SKILL.md` (y `planning-with-files` en auditorías largas).
2. **Cumplir estrictamente** `.cursor/rules/01-research-anti-hallucination.mdc`, `02-audit-framework.mdc` y `03-pricing-proposal-ar.mdc`:
   - Orden obligatorio: Web (Playwright / Chrome DevTools / lectura directa) → Redes y Google Maps (búsqueda web / Playwright / relevamiento manual) → 2–3 competidores locales.
   - **Cero alucinación**: nunca inventar métricas, seguidores, reseñas ni errores técnicos no respaldados por evidencia real o datos/capturas del usuario. Si un canal no existe, marcarlo como **"Canal ausente — Oportunidad prioritaria"**.
   - **Matriz fija 5 ejes (1 a 10)**: Identidad/Logo, Web & Conversión, Instagram/Contenido/Reels, Reputación Local (Google Maps), Consistencia Visual.
   - **Entregables fijos**: Top 3 fugas de clientes hoy, Quick Wins (7 días), Plan 30–90 días y 3 opciones de presupuesto (Esencial / Crecimiento / Integral) con **Qué incluye** y **Qué NO incluye** (precios Argentina, fines 2026).
3. **Persistir en disco** dentro de `clientes/<slug>/01-investigacion-y-planificacion/`:
   - `brief-input.md`
   - `01-investigacion-raw.md`
   - `02-auditoria-y-propuesta.md`
   - Exportables solicitados (`.pdf`, `.pptx`, `.xlsx`) usando los skills `pdf`, `pptx` y `xlsx`.

### 2. Cuando se diseña identidad, piezas o videos (`02-diseno/`)
1. Seguir `.cursor/rules/04-design-and-brand.mdc`.
2. Definir y mantener `clientes/<slug>/02-diseno/DESIGN.md` (tokens CSS, paleta accesible WCAG AA, tipografía y componentes) apoyándose en `ui-ux-pro-max` y `brand-guidelines`.
3. Ubicar proyectos de video/Reels (Remotion) dentro de `clientes/<slug>/02-diseno/video-<tema>/` siguiendo `remotion-best-practices`.

### 3. Cuando se desarrolla o audita la landing Angular (`03-web/`)
1. Seguir `.cursor/rules/05-web-angular-landing.mdc`.
2. Partir de la plantilla limpia `clientes/_plantilla/03-web/` (Angular standalone + `scripts/prerender-routes.mjs` + `robots.txt` + `sitemap.xml` + `llms.txt`).
3. Sincronizar tokens desde `clientes/<slug>/02-diseno/DESIGN.md`.
4. Antes de entregar, validar build, consola limpia (desktop y mobile `390x844` con Playwright / Chrome DevTools) y correr los skills de auditoría (`seo-audit`, `ai-seo`, `schema`, `mobile-audit`, `owasp-audit`, `secrets-audit`).
