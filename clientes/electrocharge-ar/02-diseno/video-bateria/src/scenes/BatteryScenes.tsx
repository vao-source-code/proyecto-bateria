import React from "react";
import {
  AbsoluteFill,
  Easing,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import guion from "../guion.json";

const T = guion.theme;
const FONT =
  "'Inter', 'SF Pro Display', 'Segoe UI', system-ui, -apple-system, sans-serif";

export type SceneData = (typeof guion.scenes)[number];

const Badge: React.FC<{ text: string; color?: string }> = ({
  text,
  color = T.primary,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const progress = spring({ frame, fps, config: { damping: 16, stiffness: 160 } });

  return (
    <div
      style={{
        display: "inline-flex",
        alignItems: "center",
        gap: 14,
        padding: "14px 30px",
        borderRadius: 999,
        backgroundColor: `${color}1A`,
        border: `2px solid ${color}66`,
        opacity: interpolate(frame, [0, 10], [0, 1], { extrapolateRight: "clamp" }),
        scale: `${interpolate(progress, [0, 1], [0.85, 1])}`,
      }}
    >
      <div
        style={{
          width: 14,
          height: 14,
          borderRadius: 999,
          backgroundColor: color,
          boxShadow: `0 0 18px ${color}`,
        }}
      />
      <span
        style={{
          fontFamily: FONT,
          fontSize: 30,
          fontWeight: 800,
          letterSpacing: 3,
          color,
        }}
      >
        {text}
      </span>
    </div>
  );
};

const SceneHeader: React.FC<{
  badge: string;
  title: string;
  subtitle: string;
  accent?: string;
}> = ({ badge, title, subtitle, accent = T.primary }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const titleSpring = spring({
    frame: Math.max(0, frame - 4),
    fps,
    config: { damping: 18, stiffness: 130 },
  });
  const subOpacity = interpolate(frame, [10, 24], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        textAlign: "center",
        gap: 24,
      }}
    >
      <Badge text={badge} color={accent} />
      <h1
        style={{
          margin: 0,
          fontFamily: FONT,
          fontSize: 88,
          lineHeight: 1.06,
          fontWeight: 900,
          letterSpacing: -2,
          color: T.text,
          opacity: interpolate(titleSpring, [0, 1], [0, 1]),
          translate: `0px ${interpolate(titleSpring, [0, 1], [36, 0])}px`,
        }}
      >
        {title}
      </h1>
      <p
        style={{
          margin: 0,
          fontFamily: FONT,
          fontSize: 44,
          lineHeight: 1.3,
          fontWeight: 500,
          color: T.muted,
          maxWidth: 880,
          opacity: subOpacity,
        }}
      >
        {subtitle}
      </p>
    </div>
  );
};

export const AnimatedBackground: React.FC<{ accent?: string }> = ({
  accent = T.primary,
}) => {
  const frame = useCurrentFrame();
  const glowY = interpolate(Math.sin(frame * 0.03), [-1, 1], [380, 520]);
  const glowScale = interpolate(Math.cos(frame * 0.025), [-1, 1], [0.95, 1.08]);

  return (
    <AbsoluteFill style={{ backgroundColor: T.bg, overflow: "hidden" }}>
      {/* Subtle architectural grid */}
      <svg
        width="1080"
        height="1920"
        style={{ position: "absolute", inset: 0, opacity: 0.09 }}
      >
        <defs>
          <pattern id="grid" width="72" height="72" patternUnits="userSpaceOnUse">
            <path
              d="M 72 0 L 0 0 0 72"
              fill="none"
              stroke="#94A3B8"
              strokeWidth="1.5"
            />
          </pattern>
        </defs>
        <rect width="1080" height="1920" fill="url(#grid)" />
      </svg>

      {/* Ambient radial energy glow */}
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: glowY,
          width: 900,
          height: 900,
          marginLeft: -450,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${accent}2E 0%, ${T.secondary}12 42%, transparent 72%)`,
          scale: `${glowScale}`,
        }}
      />
    </AbsoluteFill>
  );
};

/* ---------------- SCENE 1: HOOK ---------------- */
export const HookScene: React.FC<{ scene: SceneData }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const pop = spring({ frame, fps, config: { damping: 14, stiffness: 120 } });
  const chargePct = Math.round(
    interpolate(frame, [15, 95, 165], [22, 92, 80], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.bezier(0.25, 0.9, 0.3, 1),
    })
  );
  const pulse = interpolate(Math.sin(frame * 0.14), [-1, 1], [0.96, 1.04]);
  const fillHeight = (chargePct / 100) * 340;
  const barColor = chargePct < 30 ? T.warning : T.primary;

  return (
    <AbsoluteFill
      style={{
        padding: "160px 84px 260px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        alignItems: "center",
      }}
    >
      <SceneHeader
        badge={scene.badge}
        title={scene.title}
        subtitle={scene.subtitle}
      />

      {/* Animated Big Battery Hero */}
      <div
        style={{
          position: "relative",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 32,
          scale: `${interpolate(pop, [0, 1], [0.7, 1])}`,
        }}
      >
        <div
          style={{
            position: "relative",
            width: 340,
            height: 500,
            display: "flex",
            justifyContent: "center",
            alignItems: "center",
          }}
        >
          <svg width="320" height="480" viewBox="0 0 320 480">
            <defs>
              <linearGradient id="batFill" x1="0" y1="1" x2="0" y2="0">
                <stop offset="0%" stopColor={barColor} />
                <stop offset="100%" stopColor={T.secondary} />
              </linearGradient>
              <filter id="glow">
                <feGaussianBlur stdDeviation="10" result="coloredBlur" />
                <feMerge>
                  <feMergeNode in="coloredBlur" />
                  <feMergeNode in="SourceGraphic" />
                </feMerge>
              </filter>
            </defs>
            {/* Battery Terminal */}
            <rect x="108" y="12" width="104" height="32" rx="10" fill="#334155" />
            {/* Outer Shell */}
            <rect
              x="28"
              y="44"
              width="264"
              height="416"
              rx="38"
              fill={T.surface}
              stroke={barColor}
              strokeWidth="8"
            />
            {/* Dynamic Fill */}
            <rect
              x="48"
              y={440 - fillHeight - 20}
              width="224"
              height={fillHeight}
              rx="22"
              fill="url(#batFill)"
              filter="url(#glow)"
            />
            {/* Lightning Bolt */}
            <path
              d="M178 148 L118 262 L164 262 L144 356 L210 236 L164 236 Z"
              fill="#060B14"
              opacity="0.92"
              style={{
                transformOrigin: "160px 252px",
                scale: `${pulse}`,
              }}
            />
          </svg>
        </div>

        <div
          style={{
            fontFamily: FONT,
            fontSize: 96,
            fontWeight: 900,
            color: barColor,
            letterSpacing: -2,
            textShadow: `0 0 40px ${barColor}66`,
          }}
        >
          {chargePct}%
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------------- SCENE 2: 20% - 80% RANGE ---------------- */
export const RangeScene: React.FC<{ scene: SceneData }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const pct = interpolate(frame, [10, 80, 145, 210], [10, 80, 20, 76], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.22, 1, 0.36, 1),
  });
  const cardIn = spring({ frame: Math.max(0, frame - 8), fps, config: { damping: 16 } });
  const barW = 780;
  const fillW = (pct / 100) * barW;
  const inZone = pct >= 20 && pct <= 80;

  return (
    <AbsoluteFill
      style={{
        padding: "160px 84px 260px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        alignItems: "center",
      }}
    >
      <SceneHeader
        badge={scene.badge}
        title={scene.title}
        subtitle={scene.subtitle}
      />

      {/* Horizontal Precision Gauge */}
      <div
        style={{
          width: "100%",
          backgroundColor: T.surface,
          borderRadius: 40,
          padding: "56px 48px",
          border: `2px solid ${inZone ? T.primary : T.amber}55`,
          boxShadow: `0 24px 80px rgba(0,0,0,0.45)`,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 36,
          opacity: interpolate(cardIn, [0, 1], [0, 1]),
          translate: `0px ${interpolate(cardIn, [0, 1], [50, 0])}px`,
        }}
      >
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "baseline",
            width: barW,
          }}
        >
          <span
            style={{
              fontFamily: FONT,
              fontSize: 38,
              fontWeight: 700,
              color: inZone ? T.primary : T.amber,
            }}
          >
            {inZone ? "ZONA ÓPTIMA" : "DESGASTE ALTO"}
          </span>
          <span
            style={{
              fontFamily: FONT,
              fontSize: 88,
              fontWeight: 900,
              color: T.text,
            }}
          >
            {Math.round(pct)}%
          </span>
        </div>

        {/* Gauge Bar */}
        <div
          style={{
            position: "relative",
            width: barW,
            height: 110,
            borderRadius: 28,
            backgroundColor: "#1E293B",
            overflow: "hidden",
          }}
        >
          {/* Sweet spot highlight (20% to 80%) */}
          <div
            style={{
              position: "absolute",
              left: barW * 0.2,
              width: barW * 0.6,
              top: 0,
              bottom: 0,
              backgroundColor: `${T.primary}20`,
              borderLeft: `4px dashed ${T.primary}`,
              borderRight: `4px dashed ${T.primary}`,
            }}
          />
          {/* Animated charge bar */}
          <div
            style={{
              position: "absolute",
              left: 0,
              top: 12,
              bottom: 12,
              width: Math.max(24, fillW),
              borderRadius: 20,
              background: inZone
                ? `linear-gradient(90deg, ${T.primary}, ${T.secondary})`
                : `linear-gradient(90deg, ${T.warning}, ${T.amber})`,
              boxShadow: `0 0 32px ${inZone ? T.primary : T.amber}88`,
            }}
          />
        </div>

        {/* Markers */}
        <div
          style={{
            position: "relative",
            width: barW,
            height: 48,
            fontFamily: FONT,
            fontSize: 34,
            fontWeight: 800,
          }}
        >
          <span style={{ position: "absolute", left: 0, color: T.warning }}>0%</span>
          <span
            style={{
              position: "absolute",
              left: barW * 0.2 - 34,
              color: T.primary,
            }}
          >
            20%
          </span>
          <span
            style={{
              position: "absolute",
              left: barW * 0.8 - 34,
              color: T.primary,
            }}
          >
            80%
          </span>
          <span style={{ position: "absolute", right: 0, color: T.amber }}>100%</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------------- SCENE 3: AC vs DC COMPARE ---------------- */
export const CompareScene: React.FC<{ scene: SceneData }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const leftIn = spring({ frame: Math.max(0, frame - 8), fps, config: { damping: 16 } });
  const rightIn = spring({ frame: Math.max(0, frame - 22), fps, config: { damping: 16 } });

  const wavePhase = (frame * 6) % 200;

  return (
    <AbsoluteFill
      style={{
        padding: "160px 84px 260px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        alignItems: "center",
      }}
    >
      <SceneHeader
        badge={scene.badge}
        title={scene.title}
        subtitle={scene.subtitle}
        accent={T.secondary}
      />

      <div
        style={{
          display: "flex",
          flexDirection: "column",
          gap: 36,
          width: "100%",
        }}
      >
        {/* AC Card (Recommended) */}
        <div
          style={{
            backgroundColor: T.surface,
            borderRadius: 36,
            padding: "44px 48px",
            border: `3px solid ${T.primary}`,
            boxShadow: `0 0 50px ${T.primary}25`,
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            opacity: interpolate(leftIn, [0, 1], [0, 1]),
            translate: `${interpolate(leftIn, [0, 1], [-80, 0])}px 0px`,
          }}
        >
          <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
            <span
              style={{
                fontFamily: FONT,
                fontSize: 32,
                fontWeight: 800,
                color: T.primary,
                letterSpacing: 2,
              }}
            >
              ✓ {scene.leftLabel}
            </span>
            <span
              style={{
                fontFamily: FONT,
                fontSize: 78,
                fontWeight: 900,
                color: T.text,
              }}
            >
              {scene.leftValue}
            </span>
            <span
              style={{
                fontFamily: FONT,
                fontSize: 36,
                fontWeight: 500,
                color: T.muted,
              }}
            >
              {scene.leftNote}
            </span>
          </div>

          {/* Calm energy pulse SVG */}
          <svg width="160" height="120" viewBox="0 0 160 120">
            <rect
              x="16"
              y="20"
              width="128"
              height="80"
              rx="20"
              fill={`${T.primary}18`}
              stroke={T.primary}
              strokeWidth="4"
            />
            <path
              d={`M 30 60 Q 55 ${40 + Math.sin(wavePhase * 0.08) * 14}, 80 60 T 130 60`}
              fill="none"
              stroke={T.primary}
              strokeWidth="8"
              strokeLinecap="round"
            />
          </svg>
        </div>

        {/* DC Card (Occasional) */}
        <div
          style={{
            backgroundColor: T.surface,
            borderRadius: 36,
            padding: "44px 48px",
            border: `2px solid ${T.amber}88`,
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            opacity: interpolate(rightIn, [0, 1], [0, 1]),
            translate: `${interpolate(rightIn, [0, 1], [80, 0])}px 0px`,
          }}
        >
          <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
            <span
              style={{
                fontFamily: FONT,
                fontSize: 32,
                fontWeight: 800,
                color: T.amber,
                letterSpacing: 2,
              }}
            >
              ⚡ {scene.rightLabel}
            </span>
            <span
              style={{
                fontFamily: FONT,
                fontSize: 78,
                fontWeight: 900,
                color: T.text,
              }}
            >
              {scene.rightValue}
            </span>
            <span
              style={{
                fontFamily: FONT,
                fontSize: 36,
                fontWeight: 500,
                color: T.muted,
              }}
            >
              {scene.rightNote}
            </span>
          </div>

          {/* High-heat indicator SVG */}
          <svg width="160" height="120" viewBox="0 0 160 120">
            <rect
              x="16"
              y="20"
              width="128"
              height="80"
              rx="20"
              fill={`${T.amber}18`}
              stroke={T.amber}
              strokeWidth="4"
            />
            <path
              d={`M 28 60 L 46 ${34 + Math.sin(wavePhase * 0.2) * 10} L 64 84 L 82 32 L 100 84 L 118 36 L 132 60`}
              fill="none"
              stroke={T.amber}
              strokeWidth="7"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------------- SCENE 4: SHIELD & BULLETS ---------------- */
export const ShieldScene: React.FC<{ scene: SceneData }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const shieldPop = spring({ frame, fps, config: { damping: 14, stiffness: 130 } });
  const bullets = scene.bullets ?? [];

  return (
    <AbsoluteFill
      style={{
        padding: "160px 84px 260px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        alignItems: "center",
      }}
    >
      <SceneHeader
        badge={scene.badge}
        title={scene.title}
        subtitle={scene.subtitle}
      />

      {/* Shield Icon */}
      <div
        style={{
          scale: `${interpolate(shieldPop, [0, 1], [0.6, 1])}`,
          marginTop: -12,
        }}
      >
        <svg width="200" height="220" viewBox="0 0 200 220">
          <path
            d="M100 14 L182 46 V108 C182 158 146 192 100 208 C54 192 18 158 18 108 V46 Z"
            fill={`${T.primary}1C`}
            stroke={T.primary}
            strokeWidth="8"
          />
          <path
            d="M66 112 L92 138 L138 84"
            fill="none"
            stroke={T.primary}
            strokeWidth="12"
            strokeLinecap="round"
            strokeLinejoin="round"
          />
        </svg>
      </div>

      {/* Staggered Checklist */}
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          gap: 24,
          width: "100%",
        }}
      >
        {bullets.map((item, idx) => {
          const itemSpring = spring({
            frame: Math.max(0, frame - 18 - idx * 18),
            fps,
            config: { damping: 16, stiffness: 140 },
          });
          return (
            <div
              key={item}
              style={{
                backgroundColor: T.surface,
                borderRadius: 28,
                padding: "30px 36px",
                border: `2px solid ${T.primary}44`,
                display: "flex",
                alignItems: "center",
                gap: 24,
                opacity: interpolate(itemSpring, [0, 1], [0, 1]),
                translate: `0px ${interpolate(itemSpring, [0, 1], [40, 0])}px`,
              }}
            >
              <div
                style={{
                  width: 48,
                  height: 48,
                  borderRadius: 999,
                  backgroundColor: `${T.primary}22`,
                  color: T.primary,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  fontFamily: FONT,
                  fontSize: 30,
                  fontWeight: 900,
                  flexShrink: 0,
                }}
              >
                ✓
              </div>
              <span
                style={{
                  fontFamily: FONT,
                  fontSize: 40,
                  fontWeight: 700,
                  color: T.text,
                }}
              >
                {item}
              </span>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/* ---------------- SCENE 5: CTA ---------------- */
export const CtaScene: React.FC<{ scene: SceneData }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const btnSpring = spring({
    frame: Math.max(0, frame - 12),
    fps,
    config: { damping: 12, stiffness: 120 },
  });
  const ringScale = interpolate((frame % 45) / 45, [0, 1], [0.95, 1.35]);
  const ringOpacity = interpolate((frame % 45) / 45, [0, 1], [0.65, 0]);

  return (
    <AbsoluteFill
      style={{
        padding: "200px 84px 280px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        alignItems: "center",
      }}
    >
      <SceneHeader
        badge={scene.badge}
        title={scene.title}
        subtitle={scene.subtitle}
      />

      {/* Pulsing CTA Pill */}
      <div
        style={{
          position: "relative",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          scale: `${interpolate(btnSpring, [0, 1], [0.75, 1])}`,
        }}
      >
        <div
          style={{
            position: "absolute",
            inset: -16,
            borderRadius: 999,
            border: `4px solid ${T.primary}`,
            opacity: ringOpacity,
            scale: `${ringScale}`,
          }}
        />
        <div
          style={{
            padding: "36px 76px",
            borderRadius: 999,
            background: `linear-gradient(135deg, ${T.primary}, ${T.secondary})`,
            boxShadow: `0 20px 70px ${T.primary}66`,
            fontFamily: FONT,
            fontSize: 54,
            fontWeight: 900,
            color: "#060B14",
            letterSpacing: -1,
          }}
        >
          ⚡ {scene.ctaText ?? guion.brand}
        </div>
      </div>

      <div
        style={{
          fontFamily: FONT,
          fontSize: 38,
          fontWeight: 600,
          color: T.muted,
          textAlign: "center",
        }}
      >
        100% Energía • Más vida útil para tu batería
      </div>
    </AbsoluteFill>
  );
};
