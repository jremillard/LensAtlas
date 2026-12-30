"""Zoom lens, 7 elements, 38.7 to 102.8 mm, f/4.6 to 9.2. Optiland 0.7.1.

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
    1: (13.64, 8.196982),
    2: (7.56, 28.91361),
    3: (3.8, 62.96661),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.965458, 1.31248e-05, 1.8698e-08, -1.66458e-09, 6.14529e-11),
    9: (-120.45816, 2.01674e-05, 2.22357e-07, 8.78361e-09, -6.15904e-11),
    10: (-0.239028, 8.17941e-06, 1.57832e-07, -6.02458e-09, 7.25106e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (20.151, 2.44, 1.54814),  # 1
        (78.281, 1.5, None),
        (-18.453, 1.5, 1.883),
        (70.953, 1.4, None),
        (35.984, 3.12, 1.49831),  # 5
        (-25.897, 1.42, None),
        (47.279, 3.09, 1.497),
        (-18.029, d8, None),
        (-64.626, 3.38, 1.54072),
        (-16.167, 1.65, None),  # 10
        (-13.2, 1.5, 1.755),
        (-39.102, 3.06, None),
        (-12.13, 1.5, 1.497),
        (-57.668, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-10")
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
