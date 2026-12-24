import { ChangeDetectionStrategy, Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet],
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    <main class="hero">
      <div class="container">
        <p class="eyebrow">{{ brandName() }}</p>
        <h1>Propuesta de valor clara y directa</h1>
        <p class="lead">
          Plantilla Angular standalone lista para personalizar con los hallazgos de
          <code>01-investigacion-y-planificacion/</code> y los tokens de
          <code>02-diseno/DESIGN.md</code>.
        </p>
        <a class="cta" [href]="whatsappUrl()" target="_blank" rel="noopener noreferrer">
          Consultar por WhatsApp
        </a>
      </div>
    </main>
    <router-outlet />
  `,
  styles: [`
    .hero {
      min-height: 80vh;
      display: grid;
      place-items: center;
      padding: 2rem 1.25rem;
      background: var(--surface-subtle);
    }
    .container {
      max-width: 44rem;
      text-align: center;
    }
    .eyebrow {
      font-weight: 700;
      color: var(--color-primary);
      text-transform: uppercase;
      letter-spacing: 0.08em;
      font-size: 0.875rem;
      margin-bottom: 0.75rem;
    }
    h1 {
      font-size: clamp(2rem, 4vw, 3.25rem);
      line-height: 1.15;
      margin: 0 0 1rem;
    }
    .lead {
      color: var(--color-on-surface-variant);
      margin: 0 0 2rem;
    }
    .cta {
      display: inline-block;
      padding: 0.9rem 1.75rem;
      border-radius: var(--radius-btn);
      background: var(--color-primary);
      color: #ffffff;
      font-weight: 700;
      text-decoration: none;
    }
    .cta:hover {
      background: var(--color-primary-deep);
    }
  `]
})
export class AppComponent {
  readonly brandName = signal('[Nombre del Cliente]');
  readonly whatsappUrl = signal('https://wa.me/5491100000000');
}
