"""Zoom lens, 7 elements, 3.33 to 9.31 mm, f/2.8 to 4.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d7, d10, d12, d18
    1: (5.7, 0.52, 0.5, 1.53, 0.5157369),
    2: (2.87, 0.53, 1.17, 3.68, 0.5442753),
    3: (0.5, 0.5, 3.08, 4.17, 0.5711048),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0050544, -0.0003041, 1.3506e-05),
    4: (0.0, -3.2227e-05, -0.00012567, -8.9687e-06),
    6: (0.0, -0.001438, -9.5797e-05, -2.0801e-05),
    10: (0.0, 0.0085253, 0.00075797, 0.00038118),
    12: (0.0, 0.0022048, -0.00099656, 2.9107e-05),
    14: (0.0, 0.0020807, -2.974e-06, 1.0497e-06),
}  # fmt: skip


def rows(d4, d7, d10, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-5.49, 0.5, 1.5891),  # 1
        (3.37, 0.75, None),
        (6.7, 0.87, 1.7552),
        (46.83, d4, None),
        (INF, 0.0, None),  # 5
        (3.33, 1.45, 1.4875),
        (-9.97, d7, None),
        (4.42, 1.07, 1.6204),
        (-5.45, 0.5, 1.7282),
        (6.26, d10, None),  # 10
        (-9.25, 0.5, 1.5182),
        (4.64, d12, None),
        (8.28, 1.37, 1.6485),
        (-6.31, 0.1, None),
        (INF, 1.44, 1.5477),  # 15
        (INF, 0.8, None),
        (INF, 0.6, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042651B2/embodiment-5")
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
