#!/usr/bin/env python3
import asyncio
import json
import math
import subprocess
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
GUION_PATH = ROOT / "src" / "guion.json"
AUDIO_DIR = ROOT / "public" / "audio"
TIMINGS_PATH = ROOT / "src" / "timings.json"


def get_audio_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


async def generate_all():
    guion = json.loads(GUION_PATH.read_text(encoding="utf-8"))
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    voice = guion.get("voice", "es-AR-TomasNeural")
    rate = guion.get("rate", "+5%")
    fps = guion.get("fps", 30)

    timings = []
    current_frame = 0

    for idx, scene in enumerate(guion["scenes"]):
        scene_id = scene["id"]
        audio_file = AUDIO_DIR / f"scene-{idx:02d}-{scene_id}.mp3"
        communicate = edge_tts.Communicate(
            scene["narration"], voice=voice, rate=rate
        )
        await communicate.save(str(audio_file))

        dur_sec = get_audio_duration(audio_file)
        # Add 0.45s breathing room per scene (0.8s on final CTA)
        pad_sec = 0.85 if idx == len(guion["scenes"]) - 1 else 0.45
        total_sec = dur_sec + pad_sec
        dur_frames = math.ceil(total_sec * fps)

        timings.append(
            {
                "id": scene_id,
                "audio": f"audio/{audio_file.name}",
                "audioDurationSec": round(dur_sec, 3),
                "from": current_frame,
                "durationInFrames": dur_frames,
            }
        )
        current_frame += dur_frames

    result = {
        "fps": fps,
        "totalDurationInFrames": current_frame,
        "totalDurationSec": round(current_frame / fps, 2),
        "scenes": timings,
    }
    TIMINGS_PATH.write_text(
        json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Generated {len(timings)} audio clips. Total: {result['totalDurationSec']}s ({current_frame} frames)")


if __name__ == "__main__":
    asyncio.run(generate_all())
