"""ARA 1478 Cosmic Microwave Background Lab — core math (stdlib only)."""
import math

T0_K = 2.725          # measured CMB temperature today (K)
WIEN_GHZ_PER_K = 58.79  # B_nu peak: 2.821 k T / h  -> GHz per kelvin
C_MM_GHZ = 299.792458   # speed of light in mm*GHz
DIPOLE_UK = 3362.0      # dipole amplitude (microkelvin), ~369 km/s motion

def spectrum(temperature_k=T0_K, redshift=0.0):
    if temperature_k <= 0:
        raise ValueError("temperature_k must be positive")
    if redshift < 0:
        raise ValueError("redshift must be >= 0")
    peak_ghz = WIEN_GHZ_PER_K * temperature_k
    return {
        "temperature_k": round(temperature_k, 6),
        "redshift": redshift,
        "peak_ghz": round(peak_ghz, 3),
        "peak_mm": round(C_MM_GHZ / peak_ghz, 4),
        "temp_at_z_k": round(temperature_k * (1 + redshift), 4),
        "dipole_uk": DIPOLE_UK,
        "dipole_speed_km_s": 369.0,
    }

def planck_shape(freq_ghz, temperature_k=T0_K):
    """Relative B_nu shape (arbitrary units), peak normalised near 1."""
    x = freq_ghz / (WIEN_GHZ_PER_K * temperature_k) * 2.821
    if x <= 0:
        return 0.0
    return (x ** 3) / (math.exp(x) - 1) / 1.421

def patch_stats(patches):
    temps = [float(p["temp_k"]) for p in patches]
    if not temps:
        raise ValueError("patches must not be empty")
    mean = sum(temps) / len(temps)
    var = sum((t - mean) ** 2 for t in temps) / len(temps)
    hottest = max(patches, key=lambda p: float(p["temp_k"]))
    coldest = min(patches, key=lambda p: float(p["temp_k"]))
    return {
        "patches": len(temps),
        "mean_k": round(mean, 6),
        "rms_uk": round(math.sqrt(var) * 1e6, 2),
        "hottest": hottest.get("name", "?"),
        "coldest": coldest.get("name", "?"),
        "span_uk": round((max(temps) - min(temps)) * 1e6, 2),
    }

DEMO_PATCHES = [
    {"name": "north-galactic-pole", "temp_k": 2.72531},
    {"name": "cold-spot", "temp_k": 2.72462},
    {"name": "sachs-wolfe-plateau", "temp_k": 2.72508},
    {"name": "dipole-apex", "temp_k": 2.72840},
    {"name": "dipole-antapex", "temp_k": 2.72170},
    {"name": "equatorial-band", "temp_k": 2.72502},
    {"name": "south-galactic-pole", "temp_k": 2.72495},
    {"name": "ecliptic-north", "temp_k": 2.72518},
]

def demo():
    head = spectrum(T0_K, 1089.0)
    return {"agente": "ara1478", "reference": "fixed fictional demo, 2026-12-18",
            "headline": head, "patch_stats": patch_stats(DEMO_PATCHES),
            "patches": DEMO_PATCHES}

def analyze(payload):
    if isinstance(payload, dict) and "patches" in payload:
        out = patch_stats(payload["patches"])
        out.update(spectrum(float(payload.get("temperature_k", T0_K)),
                            float(payload.get("redshift", 0))))
        return out
    return spectrum(float(payload.get("temperature_k", T0_K)),
                    float(payload.get("redshift", 0)))

def grafico_svg():
    pts = []
    for i in range(121):
        f = 10 + i * 5  # 10..610 GHz
        y = planck_shape(f)
        pts.append(f"{60 + i * 5.6:.1f},{330 - y * 260:.1f}")
    peak_x = 60 + (WIEN_GHZ_PER_K * T0_K - 10) / 5 * 5.6
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="400" viewBox="0 0 760 400">'
        '<rect width="760" height="400" fill="#0b1322"/>'
        '<text x="60" y="42" fill="#fb923c" font-family="sans-serif" font-size="22">'
        'ARA 1478 — CMB Planck spectrum, T = 2.725 K</text>'
        f'<line x1="{peak_x:.1f}" y1="70" x2="{peak_x:.1f}" y2="330" stroke="#fde68a" stroke-dasharray="5 5"/>'
        f'<text x="{peak_x + 8:.1f}" y="92" fill="#fde68a" font-family="sans-serif" font-size="15">peak 160.2 GHz</text>'
        f'<polyline points="{" ".join(pts)}" fill="none" stroke="#fb923c" stroke-width="3"/>'
        '<line x1="60" y1="330" x2="736" y2="330" stroke="#33507a"/>'
        '<text x="60" y="360" fill="#9db4cf" font-family="sans-serif" font-size="14">frequency (GHz) 10 → 610</text>'
        '<text x="60" y="384" fill="#9db4cf" font-family="sans-serif" font-size="14">relative Bν intensity (toy model)</text>'
        '</svg>\n')
