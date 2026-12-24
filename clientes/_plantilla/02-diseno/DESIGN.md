# DESIGN.md — Sistema de Diseño de [Nombre del Cliente]

> Documento de tokens de diseño, tipografía, componentes y principios visuales de **[Nombre del Cliente]** (adaptado del patrón `DESIGN.md` de Comuseñas).
> Fuente única de verdad visual para piezas gráficas, videos/Reels (`02-diseno/`) y landing Angular (`03-web/`).

---

## 1. Identidad y Filosofía Visual
- **Tono**: [Ej. Cercano, técnico y confiable / Moderno y directo / Premium minimalista]
- **Enfoque**: Contraste accesible WCAG AA (`>= 4.5:1`), jerarquía clara *above the fold* y foco en conversión (WhatsApp / formulario).
- **Firma visual**: [Definir personalidad: bordes, sombras, tarjetas, estilo fotográfico/ilustrativo].

---

## 2. Paleta de Colores Oficial

| Token CSS | Hex / Valor | Rol / Uso |
|---|---|---|
| `--color-primary` | `#0f4c81` | Color principal de marca y CTA primario |
| `--color-primary-deep` | `#093358` | Hover / estado activo / alto contraste |
| `--color-secondary` | `#16a34a` | Acento secundario / WhatsApp / confirmaciones |
| `--surface-canvas` | `#ffffff` | Fondo principal limpio |
| `--surface-subtle` | `#f4f7fb` | Secciones alternadas suaves |
| `--color-border` | `#dce4ef` | Bordes de tarjetas y divisores |
| `--color-ink` | `#111827` | Texto principal de alto contraste |
| `--color-on-surface-variant` | `#4b5563` | Texto secundario y párrafos |

---

## 3. Tipografía
- **Títulos (Display)**: `[Ej. Plus Jakarta Sans / Inter / Lato]` (`700`, `800`)
- **Cuerpo (Body)**: `[Ej. Inter / Lato]` (`400`, `500`, `600`)
- **Iconografía**: `Material Symbols Outlined` o íconos SVG consistentes.

---

## 4. Componentes y Buenas Prácticas
1. **CTAs**: Botón primario visible sin scroll en desktop y mobile (`390x844`), con etiqueta orientada a acción concreta.
2. **Accesibilidad**: Garantizar `:focus-visible` claro en todos los elementos interactivos y soporte completo de `prefers-reduced-motion: reduce`.
3. **Sincronización**: Cualquier cambio en esta tabla debe reflejarse en `../03-web/src/styles.css`.
