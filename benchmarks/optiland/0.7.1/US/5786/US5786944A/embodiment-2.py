"""Zoom lens, 6 elements, 102 to 195 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13
    1: (13.91, 1.0, 22.457, 36.450038),
    2: (26.089, 1.0, 12.083, 64.768207),
    3: (35.789, 1.0, 3.2, 105.289536),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, 1.3697e-06, 0.0, -8.3104e-11, 0.0, 1.5066e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, -2.7994e-05, 0.0, -9.6492e-08, 0.0, 4.3136e-10, 0.0, -3.028e-12, 0.0, 7.0736e-15, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -3.3938e-05, 0.0, -1.2393e-07, 0.0, 4.3751e-10, 0.0, -3.678e-12, 0.0, 1.1085e-14, 0.0, 8.0357e-20, 0.0, 1.7989e-21),
    10: (0.0, -8.6906e-05, 2.5404e-05, -2.8828e-06, 1.3116e-07, 1.1429e-09, -4.3197e-10, -1.6606e-12, 3.2991e-13, 7.7273e-15, 4.5988e-15, 1.4722e-19, 7.8203e-20, 6.1697e-21, 3.5458e-22),
    11: (0.0, -6.519e-05, 1.3693e-05, -1.0867e-06, -1.2995e-08, 7.709e-10, 1.5613e-10, -8.2346e-12, -1.6902e-13, 2.9893e-14, 3.522e-16, -3.8277e-19, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-34.837, 2.0, 1.74),  # 1
        (-43.462, 0.971, None),
        (54.296, 5.0, 1.48749),
        (-263.35, d4, None),
        (27.536, 5.0, 1.71736),  # 5
        (20.556, 4.934, None),
        (-494.824, 9.798, 1.48749),
        (-26.145, d8, None),
        (INF, d9, None),
        (-26.328, 3.0, 1.84666),  # 10
        (-25.666, 2.5, None),
        (-28.697, 1.0, 1.618),
        (-220.191, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
