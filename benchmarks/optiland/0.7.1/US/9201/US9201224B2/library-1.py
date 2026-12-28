"""US9201224B2/library-1: zoom projection lens at three positions. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic
from scipy.optimize import brentq

INF = np.inf
WAVE = 0.55
OBJECT = 2000

POSITIONS = {  # F-number, half field, d4, d12
    1: (2.55, 29.6, 17.79, 27.89),
    2: (2.74, 26.4, 10.73, 30.38),
    3: (2.97, 23.2, 4.45, 33.26),
}

ASPHERES = {  # K, A4 to A10
    2: (-0.3497, -4.6774e-06, -7.3181e-09, -1.6602e-11, -3.9824e-14),
    10: (7.6314, 2.5045e-05, -1.8521e-07, 8.1282e-10, -3.7046e-11),
}


def rows(d4, d12):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 14."""
    return [
        (108.87, 3.5, (1.7738, 47.2)),
        (17.858, 26.84, None),
        (40.677, 3.5, (1.9229, 20.9)),
        (49.364, d4, None),
        (22.813, 7.14, (1.618, 63.4)),  # stop
        (87.988, 0.1, None),
        (22.813, 7.14, (1.618, 63.4)),
        (87.988, 5.14, None),
        (-45.11, 1.58, (1.8211, 24.1)),
        (30.13, 1.17, None),
        (66.65, 6.63, (1.5891, 61.3)),
        (-23.658, d12, None),
        (INF, 1, (1.5168, 64.2)),
        (INF, 0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, first=1, last=14, stop=5, f_number=None, angle=0.0):
    """The whole lens with its object at 2000, or a part of it for an object at infinity."""
    lens = Optic("US9201224B2/library-1")
    lens.surfaces.add(index=0, thickness=OBJECT if f_number else INF)
    for i, number in enumerate(range(first, last + 1), start=1):
        radius, thickness, glass = table[number - 1]
        extra = {}
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=number == stop,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            **extra,
        )  # fmt: skip
    lens.surfaces.add(index=last - first + 2)
    if f_number:
        lens.set_aperture("imageFNO", f_number)
    else:
        lens.set_aperture("EPD", 0.1)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(WAVE, is_primary=True)
    return lens


out = {}
for position, (f_number, half, d4, d12) in POSITIONS.items():
    top = 1.15 * half  # room for distortion at the printed image height
    lens = build(rows(d4, d12), f_number=f_number, angle=top)
    lens.ray_tracer.set_aiming("robust")
    out[f"f_{position}"] = value(lens.paraxial.f2())

    def height(angle):
        return abs(value(lens.trace_generic(0, angle / top, 0, 0, WAVE).y))

    # Distortion against the chief ray at a very small angle, scaled by the tangent.
    small = 1e-3
    scale = height(small) / math.tan(math.radians(small))
    angle = brentq(lambda a: height(a) - 11.2, 0.5 * half, top)
    out[f"dist_{position}"] = 100 * (11.2 / (scale * math.tan(math.radians(angle))) - 1)

table = rows(*POSITIONS[1][2:])
f1 = value(build(table, 1, 4, stop=1).paraxial.f2())
f2 = value(build(table, 5, 12).paraxial.f2())
f21 = value(build(table, 5, 8).paraxial.f2())  # second front group: the two equal lenses
out["f1_f2_1"] = abs(f1 / f2)
out["f2_f21_1"] = f2 / f21
print(json.dumps(out))
