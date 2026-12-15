"""Recreate the two Interplay edits in a separate directory with NumPy and FFmpeg."""
from pathlib import Path
import subprocess
import sys

import numpy as np

RATE = 48000
BAR = 240 / 114
SAX = 76.26
GUITAR = SAX + 44 * BAR
LENGTH = round(12 * BAR * RATE)
SECONDS = np.arange(LENGTH) / RATE
PCM = ["-ar", str(RATE), "-ac", "2", "-f", "f32le"]


def render(path, samples):
    subprocess.run([
        "ffmpeg", "-v", "error", "-n", *PCM, "-i", "pipe:0",
        "-af", "alimiter=limit=0.96:level=false:latency=1", "-b:a", "256k", str(path),
    ], input=samples.astype("<f4").tobytes(), check=True)


def arrange(output):
    output.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve().parents[1] / "src/static/audio/Interplay.mp3"
    data = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(source), *PCM, "pipe:1"])
    track = np.frombuffer(data, "<f4").reshape(-1, 2)
    i, j = round(SAX * RATE), round(GUITAR * RATE)
    sax = track[i:i + LENGTH].astype(float)
    guitar = track[j:j + LENGTH].astype(float)

    def duet(bars, weights):
        # Equal-power crossfade between the complete stereo breaks.
        w = np.interp(SECONDS / BAR, bars, weights)[:, None]
        left = sax * [1.31, .69] * np.sqrt(w)
        right = guitar * [.69, 1.31] * np.sqrt(1 - w)
        return (left + right) * .86

    chorus = duet(
        [0, 1.9, 2, 3.86, 4, 4.89, 5, 5.86, 6, 6.9, 7, 8, 9, 10, 11, 11.91],
        [1, 1, 0, 0, 1, 1, 0, 0, .62, .57, .35, .6, .44, .52, .49, .83],
    )
    short = np.vstack([track[:round((SAX - 32 * BAR) * RATE)], chorus, track[round(232.05 * RATE):]])
    short = np.tanh(short * .91)
    render(output / "Interplay-After-Hours.mp3", short * .98 / np.max(abs(short)))

    chorus = duet(
        [0, .79, 1, 1.9, 2, 3.83, 4, 4.9, 5, 5.87, 6, 7, 8, 9, 10, 10.87, 11.04, 12],
        [0, 0, .55, .64, .03, .03, .9, .85, .08, .08, .62, .37, .6, .43, .49, .48, 0, 0],
    )
    # Preserve the singer's exit and the guitar's return to the last verse.
    fade_in = np.clip((SECONDS - .75 * BAR) / .2, 0, 1)
    fade_out = 1 - np.clip((SECONDS - 11 * BAR) / .22, 0, 1)
    k = (fade_in * fade_out)[:, None]
    full = track.copy()
    full[j:j + LENGTH] = k * chorus + (1 - k) * guitar
    render(output / "Interplay-Duet-Mix.mp3", full)


if __name__ == "__main__":
    arrange(Path(sys.argv[1]))
