"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.28  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (13.1802, 3.4399, 3.4089),
    2: (6.5072, 3.9506, 9.5712),
    3: (0.1, 13.6367, 6.2923),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00053449, -3.558e-06, 3.3473e-08),
    3: (0.0, -0.00019012, 3.2872e-06, -1.0062e-07),
    8: (0.0, -0.00036453, -1.0539e-06, -5.2965e-08),
    17: (0.0, 0.0012316, -1.8396e-05, 1.9162e-07),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-12.1, 8.3, 1.5091),  # 1
        (INF, 0.92, None),
        (-7.82, 1.1, 1.6204),
        (17.62, 1.9, None),
        (32.07, 1.62, 1.7234),  # 5
        (-20.18, d6, None),
        (INF, 0.0, None),
        (12.55, 1.64, 1.6204),
        (-19.0, 0.78, None),
        (5.96, 2.02, 1.4875),  # 10
        (-43.51, 0.1, None),
        (18.74, 1.1, 1.7552),
        (4.11, d13, None),
        (22.73, 1.3, 1.6779),
        (9.9, d15, None),  # 15
        (13.96, 2.3, 1.4875),
        (-8.06, 0.1, None),
        (INF, 1.2, 1.5163),
        (INF, 1.34, 1.5477),
        (INF, 0.3, None),  # 20
        (INF, 0.75, 1.5163),
        (INF, 1.19, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079328B2/lens-table-1")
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
