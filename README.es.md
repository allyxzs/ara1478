[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

# ARA 1478 — Cosmic Microwave Background Lab

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Lee la luz más antigua del universo, un parche de cielo a la vez.

**laboratorio de temperatura y fluctuaciones del fondo cósmico de microondas** · Python · local-first · `127.0.0.1:14780` · EN/PT/ES

## Qué hace

- Pico del espectro de Planck (Wien) para cualquier temperatura del FCM
- Temperatura al corrimiento z: T(z) = T₀(1+z), hasta la recombinación
- Estadísticas de parches del cielo: media, RMS de fluctuaciones en µK, punto más caliente/frío
- Amplitud del dipolo por nuestro movimiento de 369 km/s

## Demo (salida real)

```bash
./bin/ara1478 demo
```

```json
{
  "headline": {
    "peak_ghz": 160.203,
    "peak_mm": 1.8713,
    "temp_at_z_k": 2970.25,
    "dipole_uk": 3362.0
  },
  "patch_stats": {
    "patches": 8,
    "rms_uk": 1685.37
  }
}
```

![Captura de la interfaz oscura premium](assets/print.png)

## Gráfico generado por el agente

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1478 serve          # http://127.0.0.1:14780
./bin/ara1478 demo
./bin/ara1478 analyze exemplo/patches.json
./bin/ara1478 grafico assets/grafico.svg
./bin/ara1478 --version
make check
```

Comando principal con el ejemplo incluido: `./bin/ara1478 analyze exemplo/patches.json`.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1478","porta":14780}`
- `GET /api/demo` — deterministic offline demo
- `POST /api/analyze` — JSON body with the panel fields; returns the computed results

The web UI is complete in English, Portuguese and Spanish (selector + saved
preference, English by default).

## Pruebas

```bash
make check
```

Tests cover the core math, the HTTP API and the three languages (same i18n
keys in EN/PT/ES, linked READMEs), plus a byte-for-byte `grafico.svg` diff.

## Privacidad

Local and private: the server binds only to `127.0.0.1:14780`, standard
library only, zero dependencies, no CDN, no telemetry, nothing leaves your
machine.

## Límites honestos

Modelos educativos de juguete, con fórmulas de libro de texto y datos ficticios fijos en la demo. No sustituye instrumentos profesionales, datos oficiales (COBE/WMAP/Planck, LIGO/Virgo/KAGRA, IceCube, Pierre Auger) ni asesoramiento experto.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
