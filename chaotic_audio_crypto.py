#!/usr/bin/env python3
"""
Chaotic Audio Encryption and Decryption using Logistic Map (CLI)
Standard-library only: works with any Python 3 installation.

Usage:
  python3 chaotic_audio_crypto.py encrypt input.wav encrypted.wav --x0 0.382914 --r 3.9875
  python3 chaotic_audio_crypto.py decrypt encrypted.wav recovered.wav --x0 0.382914 --r 3.9875
"""

import argparse
import struct
import wave


def logistic_keystream(length: int, x0: float, r: float, burn_in: int = 200) -> list[int]:
    if not (0.0 < x0 < 1.0):
        raise ValueError("Initial seed x0 must lie strictly in (0, 1).")
    if not (3.57 < r <= 4.0):
        raise ValueError("Parameter r should lie in the chaotic regime (3.57, 4.0].")

    x = x0
    for _ in range(burn_in):
        x = r * x * (1.0 - x)

    key = []
    for _ in range(length):
        x = r * x * (1.0 - x)
        key.append(int(x * 65536) & 0xFFFF)
    return key


def process_wav(src_path: str, dst_path: str, x0: float, r: float) -> None:
    with wave.open(src_path, "rb") as wf:
        params = wf.getparams()
        if params.sampwidth != 2:
            raise ValueError("Only 16-bit PCM WAV files are supported.")
        raw = wf.readframes(params.nframes)

    count = len(raw) // 2
    samples = struct.unpack(f"<{count}H", raw)
    key = logistic_keystream(count, x0, r)
    transformed = [s ^ k for s, k in zip(samples, key)]

    with wave.open(dst_path, "wb") as wf:
        wf.setparams(params)
        wf.writeframes(struct.pack(f"<{count}H", *transformed))


def main() -> None:
    parser = argparse.ArgumentParser(description="Logistic-Map Chaotic Audio Encryption/Decryption")
    parser.add_argument("mode", choices=["encrypt", "decrypt"])
    parser.add_argument("input", help="Input 16-bit PCM WAV file")
    parser.add_argument("output", help="Output WAV file")
    parser.add_argument("--x0", type=float, default=0.382914, help="Initial seed (0 < x0 < 1)")
    parser.add_argument("--r", type=float, default=3.9875, help="Growth parameter (3.57 < r <= 4.0)")
    args = parser.parse_args()

    process_wav(args.input, args.output, args.x0, args.r)
    print(f"{args.mode.title()} complete: {args.output} (x0={args.x0}, r={args.r})")


if __name__ == "__main__":
    main()
