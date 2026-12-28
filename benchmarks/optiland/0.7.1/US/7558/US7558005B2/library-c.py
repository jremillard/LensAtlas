"""US7558005B2/library-c: miniature camera lens with plastic aspheres, f = 4.57. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic
from scipy.optimize import brentq

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
D = WAVES[1]
E = 0.546074  # the printed focal lengths are for this wavelength
FIELDS = (0, 22, 32.2)
VIGNETTING = {32.2: (-0.182537, 0.182554)}  # field angle: VDY, VCY, only for zemax_ih
TOP = 33.0  # field angle above the printed image height

ROWS = [  # radius, thickness, (index, Abbe number), K, A4 to A10
    (1.50432, 0.67, (1.69008, 53.2), -0.07531, 7.58325e-03, -1.22299e-02, 3.49701e-02, -4.58337e-02),  # stop
    (5.066, 0.142, None, 0, -4.05709e-02, -9.69446e-02, 1.61929e-02, -1.16837e-01),
    (-9.31311, 0.4, (1.632, 23.4), 0, -9.07281e-03, -1.20741e-01, 8.01632e-02, -1.54025e-01),
    (6.60083, 0.569, None, 29.18577, 9.77258e-02, 3.08518e-02, -1.32978e-02, 1.12021e-01),
    (-1.88655, 0.496, (1.53318, 57), 1.323874, -2.3112e-02, 2.33887e-02, 7.69382e-03, -1.11013e-02),
    (-1.41742, 0.753, None, 0.144271, 4.25056e-02, 6.18286e-03, 3.23716e-02, -1.21572e-03),
    (-3.92321, 0.7, (1.53318, 57), 0.628952, -2.4893e-02, 1.13065e-02, -5.71092e-04, -6.60843e-05),
    (14.3304, 0.42, None, 0, -5.10307e-02, 7.39725e-03, -1.39838e-03, 1.05302e-04),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.45, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=10, angles=FIELDS, main=D):
    lens = Optic("US7558005B2/library-c")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(ROWS[first - 1 : last], start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=i == 1,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            **extra,
        )  # fmt: skip
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("EPD", 1.54)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    for wave in (WAVES[0], main, WAVES[2]):
        lens.wavelengths.add(wave, is_primary=wave == main)
    return lens


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    out = 0.0
    for angle in FIELDS:
        vdy, vcy = VIGNETTING.get(angle, (0.0, 0.0))
        px, py = np.zeros(2), vdy + np.array([1.0, -1.0]) * (1 - vcy)
        for wave in WAVES:
            rays = lens.trace_generic(0, angle / FIELDS[-1], px, py, wave)
            out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


lens = build()
y, u = lens.paraxial.marginal_ray()
f = value(lens.paraxial.f2())
out = {
    "f": value(build(main=E).paraxial.f2()),
    "zemax_f": abs(f),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": largest(),
}
for first in (1, 3, 5, 7):
    out[f"f_{first}_{first + 1}"] = value(build(first, first + 1, main=E).paraxial.f2())

chief = build(angles=(0, TOP))
chief.ray_tracer.set_aiming("robust")


def height(angle):
    return abs(value(chief.trace_generic(0, angle / TOP, 0, 0, D).y))


# Distortion against the chief ray at a very small angle, scaled by the tangent.
small = 1e-3
scale = height(small) / math.tan(math.radians(small))
angle = brentq(lambda a: height(a) - 2.85, 20, TOP)
out["dist"] = 100 * (2.85 / (scale * math.tan(math.radians(angle))) - 1)
print(json.dumps(out))
