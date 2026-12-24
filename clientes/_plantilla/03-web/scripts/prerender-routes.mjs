import fs from 'node:fs';
import path from 'node:path';

/**
 * Script de prerenderizado estático por ruta (patrón heredado de landing_page_comusenias).
 * Genera archivos dist/landing/browser/<slug>/index.html con metadatos únicos,
 * BreadcrumbList JSON-LD y fallback semántico dentro de <app-root> para SEO y AI-SEO.
 */
const DIST_DIR = path.resolve(process.cwd(), 'dist/landing/browser');
const BASE_HTML_PATH = path.join(DIST_DIR, 'index.html');
const SITE_ORIGIN = 'https://ejemplo-cliente.com.ar';

const ROUTES = [
  {
    slug: 'servicios',
    title: 'Servicios | [Nombre del Cliente]',
    description: 'Conocé nuestros servicios principales y solicitá presupuesto por WhatsApp.',
    ogType: 'website',
    breadcrumbName: 'Servicios',
    bodyHtml: `
      <header>
        <h1>Servicios de [Nombre del Cliente]</h1>
        <p>Descripción verificada de los servicios principales del negocio.</p>
      </header>
      <main>
        <nav><a href="/">Inicio</a> | <a href="/contacto">Contacto</a></nav>
      </main>
    `
  },
  {
    slug: 'contacto',
    title: 'Contacto | [Nombre del Cliente]',
    description: 'Contactanos por WhatsApp, correo o formulario para recibir asesoramiento.',
    ogType: 'website',
    breadcrumbName: 'Contacto',
    bodyHtml: `
      <header>
        <h1>Contacto — [Nombre del Cliente]</h1>
        <p>Canales oficiales de atención y ubicación.</p>
      </header>
      <main>
        <nav><a href="/">Inicio</a> | <a href="/servicios">Servicios</a></nav>
      </main>
    `
  }
];

function escapeAttr(value) {
  return value.replace(/"/g, '&quot;');
}

function buildBreadcrumbScript(canonicalUrl, breadcrumbName) {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      {
        '@type': 'ListItem',
        position: 1,
        name: 'Inicio',
        item: `${SITE_ORIGIN}/`
      },
      {
        '@type': 'ListItem',
        position: 2,
        name: breadcrumbName,
        item: canonicalUrl
      }
    ]
  };
  return `<script type="application/ld+json" id="route-breadcrumb-schema">${JSON.stringify(schema)}</script>`;
}

function prerender() {
  if (!fs.existsSync(BASE_HTML_PATH)) {
    console.error(`[prerender] No se encontró ${BASE_HTML_PATH}. Ejecutá ng build primero.`);
    process.exit(1);
  }

  const baseHtml = fs.readFileSync(BASE_HTML_PATH, 'utf8');

  for (const route of ROUTES) {
    const canonicalSlug = route.canonicalSlug || route.slug;
    const canonicalUrl = `${SITE_ORIGIN}/${canonicalSlug}`;
    let html = baseHtml;

    html = html.replace(/<title>[\s\S]*?<\/title>/i, `<title>${route.title}</title>`);
    html = html.replace(
      /<meta\s+name="description"\s+content="[^"]*"\s*\/?>/i,
      `<meta name="description" content="${escapeAttr(route.description)}">`
    );
    html = html.replace(
      /<link\s+rel="canonical"\s+href="[^"]*"\s*\/?>/i,
      `<link rel="canonical" href="${canonicalUrl}">`
    );
    html = html.replace(
      /<meta\s+property="og:type"\s+content="[^"]*"\s*\/?>/i,
      `<meta property="og:type" content="${route.ogType}" />`
    );
    html = html.replace(
      /<meta\s+property="og:title"\s+content="[^"]*"\s*\/?>/i,
      `<meta property="og:title" content="${escapeAttr(route.title)}" />`
    );
    html = html.replace(
      /<meta\s+property="og:description"\s+content="[^"]*"\s*\/?>/i,
      `<meta property="og:description" content="${escapeAttr(route.description)}" />`
    );
    html = html.replace(
      /<meta\s+property="og:url"\s+content="[^"]*"\s*\/?>/i,
      `<meta property="og:url" content="${canonicalUrl}" />`
    );

    const breadcrumbTag = buildBreadcrumbScript(canonicalUrl, route.breadcrumbName);
    html = html.replace('</head>', `  ${breadcrumbTag}\n</head>`);

    const fallbackBlock = `<div style="position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0;">${route.bodyHtml}</div>`;
    html = html.replace(
      /(<app-root[^>]*>)[\s\S]*?(<\/app-root>)/i,
      `$1\n    ${fallbackBlock}\n  $2`
    );

    const outDir = path.join(DIST_DIR, route.slug);
    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(path.join(outDir, 'index.html'), html, 'utf8');
    console.log(`[prerender] ✔ Generado dist/landing/browser/${route.slug}/index.html`);
  }
}

prerender();
