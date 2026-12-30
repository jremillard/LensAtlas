"""Zoom lens, 6 elements, 5.05 to 15.03 mm, f/2.85 to 5.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (13.5, 4.11, 4.28, 1.001132),
    2: (4.16, 2.88, 10.24, 1.002718),
    3: (0.8, 2.11, 16.97, 1.002788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000367661, -1.62836e-06, 4.29338e-08, -3.49687e-10),
    11: (0.0, 0.000578942, 6.97475e-05, -1.16748e-05, 7.07112e-07),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-30.405, 1.3, 1.72874),  # 1
        (5.5, 1.08, None),
        (7.258, 1.8, 1.847),
        (13.0, d4, None),
        (6.388, 2.2, 1.697),  # 5
        (-16.855, 1.95, None),
        (-5.458, 1.0, 1.846659),
        (-57.388, 0.8, None),
        (INF, d9, None),
        (11.34, 1.5, 1.583126),  # 10
        (-15.429, d11, None),
        (13.732, 1.5, 1.487),
        (INF, 0.2, None),
        (INF, 3.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191896B1/example-8")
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
