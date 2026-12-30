"""Zoom lens, 11 elements, 6.39763 to 62.6973 mm, f/2.8312 to 3.6378. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d12, d18, d20
    1: (1.0, 23.39674, 5.09105, 3.97902, 4.89005),
    2: (13.0492, 11.34755, 0.97942, 5.27649, 7.70421),
    3: (22.1968, 2.2, 0.8, 10.9229, 2.23718),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9699, 1.5746e-05, -6.719e-08, 1.753e-09, 0.0),
    19: (0.4544, -0.00017737, -1.4118e-05, 1.0786e-06, -2.882e-08),
    20: (29.7571, -9.0947e-05, -1.5903e-05, 1.2881e-06, -2.9941e-08),
}  # fmt: skip


def rows(d6, d11, d12, d18, d20):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (46.4625, 1.8, 1.84666),  # 1
        (30.6454, 0.16, None),
        (31.5579, 6.15, 1.497),
        (-396.8751, 0.15, None),
        (26.0058, 4.25, 1.618),  # 5
        (97.7731, d6, None),
        (110.1228, 1.1, 1.883),
        (8.437, 4.2, None),
        (-22.0281, 0.85, 1.51742),
        (10.618, 3.55, 1.84666),  # 10
        (63.2347, d11, None),
        (INF, d12, None),
        (7.5612, 3.5, 1.58313),
        (-10.2086, 0.8, 1.72916),
        (-21.8741, 0.2, None),  # 15
        (12.4993, 2.2, 1.497),
        (43.6982, 0.8, 1.71736),
        (5.073, d18, None),
        (10.3805, 2.9, 1.497),
        (-34.5689, d20, None),  # 20
        (INF, 1.2, 1.51633),
        (INF, 1.1, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2001, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829101B2/example-6")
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
