"""Zoom lens, 6 elements, 4.4 to 8.8 mm, f/2.8 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (4.77, 0.1, 4.13, 0.711714),
    2: (1.78, 2.61, 3.49, 0.710075),
    3: (0.22, 8.22, 0.56, 0.672186),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.2, 0.00355109, 0.000256305, -2.33716e-05, 2.0783e-06),
    6: (-0.728, 0.000703429, -1.42131e-05, 5.98131e-05, -1.12393e-05),
    12: (-3.851, 0.0017418, 8.82987e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (12.646, 0.6, 1.6935),  # 1
        (3.067, 1.08, None),
        (4.805, 0.75, 1.84666),
        (7.074, d4, None),
        (INF, 0.1, None),  # 5
        (3.743, 0.8, 1.6779),
        (-15.671, 0.89, None),
        (-5.791, 0.6, 1.76182),
        (4.399, 0.39, None),
        (14.092, 0.96, 1.7859),  # 10
        (-4.706, d11, None),
        (5.551, 0.8, 1.788),
        (6.983, d13, None),
        (INF, 0.5, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-3")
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
