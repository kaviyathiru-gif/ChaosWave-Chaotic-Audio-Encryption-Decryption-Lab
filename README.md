# ChaosWave — Chaotic Audio Encryption and Decryption Using Logistic Map

An applied cryptography and digital signal-processing project demonstrating **logistic-map chaotic keystream encryption** on 16-bit PCM audio, delivered as both a **self-contained interactive web lab (`index.html`)** and a **Python CLI script (`python/chaotic_audio_crypto.py`)**.

## How It Works

The logistic map generates a deterministic yet highly sensitive chaotic sequence:

```text
x_{n+1} = r * x_n * (1 - x_n)    where 0 < x_0 < 1 and 3.57 < r <= 4.0
```

1. **Burn-In**: Discards the first `200` transient iterations to enter the fully chaotic regime.
2. **Diffusion (XOR)**: Scales each `x_n` into a 16-bit unsigned integer keystream and XORs it with each PCM audio sample.
3. **Symmetric Recovery**: Re-applying the exact `(x0, r)` key restores the audio **100% bit-for-bit**, while even a `0.00001` mismatch destroys recovery via the avalanche effect.

## Features

- **Web Audio API Playback** for Original, Encrypted, and Decrypted audio.
- **Built-in Test Signals** (Musical Triad Chord, Chirp Sweep, Formant Pulse) plus **custom `.WAV`/`.MP3` upload**.
- **Real-Time Waveforms & Chaotic Sequence Plot** rendered on HTML5 Canvas.
- **Security Metrics**: Pearson correlation, SNR (dB), and bit-exact recovery percentage.
- **WAV Export** for encrypted and recovered audio files.

## GitHub Pages Deployment

1. Extract the zip and push to your repository's `main` branch.
2. Open **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. The included `.github/workflows/deploy.yml` publishes `index.html` automatically.
