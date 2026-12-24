import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import guion from "./guion.json";
import timings from "./timings.json";
import {
  AnimatedBackground,
  CompareScene,
  CtaScene,
  HookScene,
  RangeScene,
  SceneData,
  ShieldScene,
} from "./scenes/BatteryScenes";

const T = guion.theme;
const FONT =
  "'Inter', 'SF Pro Display', 'Segoe UI', system-ui, -apple-system, sans-serif";

const TopProgressBar: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const progress = Math.min(1, frame / durationInFrames);

  return (
    <div
      style={{
        position: "absolute",
        top: 64,
        left: 84,
        right: 84,
        height: 10,
        borderRadius: 999,
        backgroundColor: "#1E293B",
        overflow: "hidden",
      }}
    >
      <div
        style={{
          width: `${progress * 100}%`,
          height: "100%",
          borderRadius: 999,
          background: `linear-gradient(90deg, ${T.primary}, ${T.secondary})`,
        }}
      />
    </div>
  );
};

const SceneSubtitle: React.FC<{ text: string; durationInFrames: number }> = ({
  text,
  durationInFrames,
}) => {
  const frame = useCurrentFrame();
  // Split narration into 2-3 readable chunks timed evenly across the scene
  const words = text.split(" ");
  const chunkSize = Math.ceil(words.length / (words.length > 16 ? 3 : 2));
  const chunks: string[] = [];
  for (let i = 0; i < words.length; i += chunkSize) {
    chunks.push(words.slice(i, i + chunkSize).join(" "));
  }
  const activeIdx = Math.min(
    chunks.length - 1,
    Math.floor((frame / Math.max(1, durationInFrames - 10)) * chunks.length)
  );
  const opacity = interpolate(
    frame,
    [0, 8, durationInFrames - 8, durationInFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  return (
    <div
      style={{
        position: "absolute",
        left: 72,
        right: 72,
        bottom: 100,
        display: "flex",
        justifyContent: "center",
        opacity,
      }}
    >
      <div
        style={{
          backgroundColor: "rgba(6, 11, 20, 0.88)",
          border: `2px solid ${T.primary}44`,
          borderRadius: 24,
          padding: "22px 36px",
          maxWidth: 920,
          textAlign: "center",
          boxShadow: "0 12px 40px rgba(0,0,0,0.5)",
        }}
      >
        <span
          style={{
            fontFamily: FONT,
            fontSize: 40,
            lineHeight: 1.32,
            fontWeight: 700,
            color: T.text,
          }}
        >
          {chunks[activeIdx]}
        </span>
      </div>
    </div>
  );
};

const renderScene = (scene: SceneData) => {
  switch (scene.type) {
    case "hook":
      return <HookScene scene={scene} />;
    case "range":
      return <RangeScene scene={scene} />;
    case "compare":
      return <CompareScene scene={scene} />;
    case "shield":
      return <ShieldScene scene={scene} />;
    case "cta":
      return <CtaScene scene={scene} />;
    default:
      return <HookScene scene={scene} />;
  }
};

export const BateriaReel: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: T.bg }}>
      <AnimatedBackground />

      {guion.scenes.map((scene, idx) => {
        const timing = timings.scenes[idx];
        return (
          <Sequence
            key={scene.id}
            from={timing.from}
            durationInFrames={timing.durationInFrames}
            name={scene.id}
          >
            <Audio src={staticFile(timing.audio)} />
            {renderScene(scene)}
            <SceneSubtitle
              text={scene.narration}
              durationInFrames={timing.durationInFrames}
            />
          </Sequence>
        );
      })}

      <TopProgressBar />
    </AbsoluteFill>
  );
};

export const MyComposition = () => {
  return (
    <Composition
      id="BateriaReel"
      component={BateriaReel}
      durationInFrames={timings.totalDurationInFrames}
      fps={timings.fps}
      width={1080}
      height={1920}
    />
  );
};
