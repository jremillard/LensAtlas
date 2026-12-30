"""Zoom lens, 7 elements, 28.388 to 54.876 mm, f/4 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (12.6392, 6.736872),
    2: (6.7872, 20.561121),
    3: (3.0198, 37.764869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.602e-07, 2.475e-08, 1.399e-10, 9.289e-14),
    2: (7.823, 2.947e-05, -7.058e-08, 3.026e-09, -6.801e-11),
    11: (-0.4726, 2.817e-05, 3.224e-07, -4.034e-09, 4.582e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-76.5278, 1.507, 1.7424),  # 1
        (40.2179, 3.0139, None),
        (25.7127, 3.3907, 1.66755),
        (-29.2007, 1.0046, None),
        (-12.1866, 1.507, 1.80384),  # 5
        (18.278, 3.3907, 1.57501),
        (-14.0414, 0.2512, None),
        (42.8368, 2.7628, 1.5186),
        (-16.1793, 1.5463, None),
        (INF, d10, None),  # 10
        (-27.9881, 3.0139, 1.7424),
        (-20.3641, 5.2744, None),
        (-10.6593, 1.507, 1.67003),
        (-60.2907, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
