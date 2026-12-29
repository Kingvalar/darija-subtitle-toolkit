import argparse
import os
from faster_whisper import WhisperModel


def format_timestamp(seconds: float) -> str:
  hours = int(seconds // 3600)
  minutes = int((seconds % 3600) // 60)
  secs = int(seconds % 60)
  millis = int((seconds - int(seconds)) * 1000)
  return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def generate_srt(
    input_path: str,
    output_path: str,
    model_size: str = "medium",
    language: str = "ar",
):
  print(f"Loading Whisper '{model_size}' model...")
  model = WhisperModel(model_size, device="cpu", compute_type="int8")

  print(f"Transcribing '{input_path}'...")
  segments, _ = model.transcribe(input_path, language=language, beam_size=5)

  with open(output_path, "w", encoding="utf-8") as srt_file:
    for i, segment in enumerate(segments, start=1):
      start = format_timestamp(segment.start)
      end = format_timestamp(segment.end)
      text = segment.text.strip()
      srt_file.write(f"{i}\n{start} --> {end}\n{text}\n\n")

  print(f"Done! Subtitles saved to: {output_path}")


if __name__ == "__main__":
  parser = argparse.ArgumentParser(
      description="Generate .srt subtitles for Darija & Arabic media."
  )
  parser.add_argument("input", help="Path to input video or audio file")
  parser.add_argument(
      "-o",
      "--output",
      help="Output .srt file path (defaults to input filename)",
  )
  parser.add_argument(
      "-m",
      "--model",
      default="medium",
      help="Whisper model size: tiny, base, small, medium, large-v3",
  )
  args = parser.parse_args()

  output_srt = args.output or f"{os.path.splitext(args.input)[0]}.srt"
  generate_srt(args.input, output_srt, model_size=args.model)
