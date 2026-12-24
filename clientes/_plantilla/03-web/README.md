# 03 — Web (Plantilla Base Angular Standalone + SEO/Prerender)

Plantilla limpia inspirada en `landing_page_comusenias` (sin dependencias específicas de Comuseñas), lista para copiar en `clientes/<slug>/03-web/`.

## Inicio rápido
```bash
npm install
npm start       # Desarrollo local en http://localhost:4200
npm run build   # Compila Angular + genera HTML estático por ruta (SEO/AI-SEO)
```

## Checklist al clonar para un nuevo cliente
1. Actualizar `name` en `package.json` y `SITE_ORIGIN` + `ROUTES` en `scripts/prerender-routes.mjs`.
2. Sincronizar los tokens CSS de `src/styles.css` con `../02-diseno/DESIGN.md`.
3. Completar metadatos, Open Graph y JSON-LD (`LocalBusiness` / `Organization`) en `src/index.html`.
4. Personalizar `src/robots.txt`, `src/sitemap.xml` y `src/llms.txt`.
5. Auditar con Playwright MCP, Chrome DevTools MCP y los skills `seo-audit`, `ai-seo`, `schema`, `mobile-audit`, `owasp-audit` y `secrets-audit`.
