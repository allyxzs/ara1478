[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

# ARA 1478 — Cosmic Microwave Background Lab

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Leia a luz mais antiga do universo, um pedaço do céu de cada vez.

**laboratório de temperatura e flutuações da radiação cósmica de fundo** · Python · local-first · `127.0.0.1:14780` · EN/PT/ES

## O que faz

- Pico do espectro de Planck (Wien) para qualquer temperatura da RCF
- Temperatura no desvio z: T(z) = T₀(1+z), até a recombinação
- Estatísticas de pedaços do céu: média, RMS das flutuações em µK, ponto mais quente/frio
- Amplitude do dipolo pelo nosso movimento de 369 km/s

## Demo (saída real)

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

![Print da interface escura premium](assets/print.png)

## Gráfico gerado pelo agente

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1478 serve          # http://127.0.0.1:14780
./bin/ara1478 demo
./bin/ara1478 analyze exemplo/patches.json
./bin/ara1478 grafico assets/grafico.svg
./bin/ara1478 --version
make check
```

Comando principal no exemplo incluído: `./bin/ara1478 analyze exemplo/patches.json`.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1478","porta":14780}`
- `GET /api/demo` — deterministic offline demo
- `POST /api/analyze` — JSON body with the panel fields; returns the computed results

The web UI is complete in English, Portuguese and Spanish (selector + saved
preference, English by default).

## Testes

```bash
make check
```

Tests cover the core math, the HTTP API and the three languages (same i18n
keys in EN/PT/ES, linked READMEs), plus a byte-for-byte `grafico.svg` diff.

## Privacidade

Local and private: the server binds only to `127.0.0.1:14780`, standard
library only, zero dependencies, no CDN, no telemetry, nothing leaves your
machine.

## Limites honestos

Modelos educativos de brinquedo, com fórmulas de livro-texto e dados fictícios fixos na demo. Não substitui instrumentos profissionais, dados oficiais (COBE/WMAP/Planck, LIGO/Virgo/KAGRA, IceCube, Pierre Auger) nem aconselhamento de especialistas.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
