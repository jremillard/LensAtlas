"""US7558005B2/library-a: miniature camera lens with plastic aspheres, f/2.94. Optiland 0.7.1."""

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
TOP = 33.0  # field angle above the printed image height

ROWS = [  # radius, thickness, (index, Abbe number), K, A4 to A10
    (1.4775, 0.593, (1.69008, 53.2), 0.463216, -1.60433e-02, 1.09091e-02, -3.6842e-02, 1.95185e-02),  # stop
    (5.0682, 0.164, None, 0, -2.86002e-02, -1.00935e-03, -1.18821e-03, -7.57342e-04),
    (-6.8347, 0.4, (1.632, 23.4), 0, 2.50805e-02, -2.94566e-02, 9.26425e-02, -9.25863e-02),
    (7.8732, 0.631, None, 14.781565, 1.23512e-01, 7.66502e-02, -5.03755e-02, 1.08034e-01),
    (-2.1226, 0.5, (1.53318, 57), 1.095637, -4.15616e-02, 2.88804e-03, 1.71083e-02, -1.00904e-02),
    (-1.5412, 0.748, None, 0.302832, 2.46892e-02, -2.83931e-03, 2.873e-02, 7.57955e-05),
    (-4.7352, 0.7, (1.53318, 57), 1.427579, -3.80804e-02, 1.29103e-02, -4.06847e-04, -1.01415e-04),
    (11.3275, 0.414, None, 0, -4.99104e-02, 7.34534e-03, -1.43693e-03, 1.12715e-04),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.45, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=10, angles=FIELDS, main=D):
    lens = Optic("US7558005B2/library-a")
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
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for angle in FIELDS:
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
