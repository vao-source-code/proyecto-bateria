# Sistema Integral por Cliente — Investigación, Diseño y Landings Angular (AR)

Monorepo **100% gratuito y sin API keys** para gestionar cada cliente de punta a punta en 3 fases ordenadas:
1. **Investigación, Auditoría, Planificación y Entregables (PDF / PPTX / XLSX)**
2. **Diseño, Identidad (`DESIGN.md`) y Video/Reels (Remotion)**
3. **Desarrollo Web de Landings en Angular (Standalone + SEO/AI-SEO + Prerender)**

---

## Arquitectura del Repositorio

```text
proyecto-bateria/
├── AGENTS.md                                      # Orquestador raíz (Antigravity / Claude Code)
├── mcp_config.example.json                        # MCPs gratuitos: Playwright, Chrome DevTools, Context7, Angular CLI
├── .cursor/
│   ├── mcp.json                                   # Configuración MCP lista para Cursor
│   └── rules/
│       ├── 01-research-anti-hallucination.mdc     # [01] Investigación verificada + cero alucinación
│       ├── 02-audit-framework.mdc                 # [01] Matriz 5 ejes (1-10) + Fugas + Quick Wins + Plan 30-90d
│       ├── 03-pricing-proposal-ar.mdc             # [01] Tarifario Argentina 2026 + 3 opciones de presupuesto
│       ├── 04-design-and-brand.mdc                # [02] DESIGN.md, identidad, UI/UX y video/Remotion
│       └── 05-web-angular-landing.mdc             # [03] Angular standalone, SEO/prerender y QA/seguridad
├── .agents/
│   └── skills/
│       ├── auditoria-empresa-ar/                  # [01] Flujo de auditoría y propuesta AR
│       ├── planning-with-files/                   # [01] Planificación persistente (GitHub)
│       ├── pdf/ pptx/ xlsx/                       # [01] Generación de entregables (anthropics/skills)
│       ├── ui-ux-pro-max/                         # [02/03] Sistema de diseño y UI/UX (desde Comuseñas)
│       ├── brand-guidelines/                      # [02] Lineamientos de marca (anthropics/skills)
│       ├── remotion-*/                            # [02] Videos y Reels programáticos
│       ├── seo-audit/ ai-seo/ schema/             # [03] SEO técnico, AI-SEO y JSON-LD (desde Comuseñas)
│       └── mobile-audit/ owasp-audit/             # [03] QA mobile, seguridad y privacidad (desde Comuseñas)
│           secrets-audit/ dependency-audit/
│           privacy-engineering/
└── clientes/
    ├── _plantilla/                                # Plantilla base para copiar por cada cliente nuevo
    │   ├── 01-investigacion-y-planificacion/
    │   │   ├── brief-input.md
    │   │   ├── 01-investigacion-raw.md
    │   │   └── README.md
    │   ├── 02-diseno/
    │   │   ├── DESIGN.md
    │   │   └── README.md
    │   └── 03-web/                                # Starter Angular standalone + prerender + SEO/llms.txt
    └── electrocharge-ar/                          # Ejemplo de cliente real organizado en las 3 áreas
        ├── 01-investigacion-y-planificacion/
        ├── 02-diseno/
        │   ├── DESIGN.md
        │   └── video-bateria/
        └── 03-web/
```

---

## 1. Configuración de MCPs (Gratis y Sin API Keys)

- **Playwright MCP**: relevamiento web y verificación visual desktop/mobile (`390x844`).
- **Chrome DevTools MCP**: consola, requests fallidos (4xx/5xx) y performance.
- **Context7 MCP**: documentación actualizada de Angular y librerías.
- **Angular CLI MCP**: generación y mejores prácticas oficiales de Angular.

### Activación rápida
- **En Antigravity**: copiá los servidores de `mcp_config.example.json` dentro de `~/.gemini/config/mcp_config.json`.
- **En Cursor**: `.cursor/mcp.json` ya viene listo para funcionar directo.

---

## 2. Cómo Crear un Nuevo Cliente

```bash
cp -r clientes/_plantilla clientes/<slug-del-cliente>
```

Luego trabajás por fase:
1. **`01-investigacion-y-planificacion/`**: completás `brief-input.md` y corrés el skill `auditoria-empresa-ar` (+ `pdf`/`pptx`/`xlsx` si querés entregar presentación o presupuesto exportado).
2. **`02-diseno/`**: definís `DESIGN.md` con `ui-ux-pro-max` / `brand-guidelines` (y creás subcarpetas `video-<tema>/` si hay Reels en Remotion).
3. **`03-web/`**: corrés `npm install && npm start` sobre la plantilla Angular, aplicás los tokens de `../02-diseno/DESIGN.md`, y auditás antes de publicar con `seo-audit`, `ai-seo`, `schema`, `mobile-audit`, `owasp-audit` y `secrets-audit`.
