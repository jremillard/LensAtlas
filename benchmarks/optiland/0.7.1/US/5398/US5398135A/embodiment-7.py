"""Zoom lens, 7 elements, 38.7 to 103 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.0, 7.5656),
    2: (8.08, 29.62438),
    3: (3.8, 65.94133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.738187, 9.32458e-06, 1.95618e-08, -2.51103e-10, 2.16283e-11),
    10: (0.154863, -6.17083e-06, 1.72522e-07, -2.64494e-09, 1.08389e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (20.0, 2.37, 1.54814),  # 1
        (59.494, 1.56, None),
        (-18.984, 2.31, 1.883),
        (78.442, 1.98, None),
        (80.501, 2.89, 1.49831),  # 5
        (-24.731, 1.05, None),
        (34.596, 3.34, 1.497),
        (-19.303, d8, None),
        (-61.429, 2.99, 1.54072),
        (-17.536, 2.26, None),  # 10
        (-17.571, 1.5, 1.755),
        (-223.793, 3.88, None),
        (-13.226, 1.5, 1.497),
        (-36.391, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-7")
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
