import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export const Main = ({ title }: { title: string }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = spring({ frame, fps, config: { damping: 14 } });

  return (
    <AbsoluteFill style={{ background: "#0e1a1c", alignItems: "center", justifyContent: "center" }}>
      <h1
        style={{
          color: "#2ee6c5",
          fontFamily: "sans-serif",
          fontSize: 120,
          textAlign: "center",
          opacity: enter,
          transform: `translateY(${interpolate(enter, [0, 1], [80, 0])}px)`,
        }}
      >
        {title}
      </h1>
    </AbsoluteFill>
  );
};
