"""Zoom lens, 8 elements, 5.8 to 16.53 mm, f/1.96 to 3.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20
    1: (9.69, 2.33, 0.44, 0.49584),
    2: (4.58, 3.39, 2.43, 0.485799),
    3: (1.43, 5.17, 5.36, 0.477727),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000867478, -2.29069e-05, 4.18462e-07, -3.71746e-09, 1.75344e-11),
    2: (0.0, 0.000789734, -3.88424e-06, -8.9663e-07, 3.55035e-08, -3.56438e-10),
    9: (0.0, -0.00112725, -6.89841e-05, -4.63941e-07, -1.62051e-07, 0.0),
    10: (0.0, -0.000587874, -8.31786e-05, 2.77664e-06, -1.93492e-07, 0.0),
    15: (0.0, -0.0117541, 0.000357416, -5.86048e-05, 5.75674e-06, -2.09336e-07),
    16: (0.0, -0.0107772, 0.000605058, -3.89222e-05, 2.04301e-06, -4.97521e-08),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (28.033, 0.72, 1.80139),  # 1
        (7.946, 1.6, None),
        (18.082, 1.51, 1.9068),
        (-124.335, 0.67, None),
        (-15.65, 0.6, 1.713),  # 5
        (15.749, d6, None),
        (7.006, 1.79, 1.5168),
        (-34.445, 0.1, None),
        (8.888, 1.72, 1.48749),
        (-25.459, 0.76, None),  # 10
        (94.713, 0.6, 1.94595),
        (10.602, 3.53, None),
        (7.168, 1.42, 1.5927),
        (42.718, d14, None),
        (-85.497, 1.5, 1.5247),  # 15
        (9.769, d16, None),
        (INF, 0.64, 1.54892),
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7626768B2/embodiment-16")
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
