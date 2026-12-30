"""Zoom lens, 7 elements, 6.77 to 19.78 mm, f/3.15 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d2, d6, d12, d14
    1: (1.43, 9.8, 7.1, 0.99),
    2: (1.6, 3.9, 7.42, 3.6),
    3: (1.98, 0.54, 7.72, 8.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00040435, -7.3924e-06, 1.68022e-07, -2.57246e-08),
    8: (0.0, -0.000882642, -2.38183e-05, 1.33282e-06, 0.0),
    13: (-79.924, -0.017318, 0.00199882, -0.000304575, 1.82465e-05),
    14: (0.0, -0.00850397, 0.000736188, -7.27057e-05, 3.35198e-06),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (63.791, 2.0, 1.497),  # 1
        (-79.329, d2, None),
        (-27.447, 1.0, 1.883),
        (6.354, 2.0, None),
        (12.933, 1.28, 1.92286),  # 5
        (56.865, d6, None),
        (INF, 0.0, None),
        (5.673, 1.66, 1.497),
        (-96.181, 0.1, None),
        (13.906, 0.5, 2.00069),  # 10
        (6.516, 1.92, 1.52249),
        (-14.038, d12, None),
        (-11.085, 1.0, 1.6935),
        (56.661, d14, None),
        (INF, 0.86, 1.53996),  # 15
        (INF, 0.27, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7423813B2/example-1")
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
