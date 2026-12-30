"""Zoom lens with a folding prism, 4.1 to 11.72 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d9, d12, d17, d19
    1: (1.0, 8.29, 6.86, 2.87, 1.0),
    2: (5.96, 3.33, 4.7, 4.68, 1.36),
    3: (8.29, 1.0, 1.0, 8.74, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00034025, 2.264e-07, -1.0953e-08),
    4: (0.0, -0.00021901, 9.7085e-08, 7.4441e-09),
    6: (0.0, 0.0005234, 1.4142e-05, -2.1045e-08),
    7: (0.0, -0.00077041, 1.0353e-05, 2.8905e-07),
    13: (0.0, -0.00059344, -1.6321e-05, -3.5256e-07),
    15: (0.0, -0.0002981, 3.4617e-06, 1.3142e-06),
}  # fmt: skip


def rows(d5, d9, d12, d17, d19):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-9.8, 4.18, 1.8467),  # 1
        (INF, 3.88, 1.8467),
        (INF, 0.1, None),
        (14.51, 1.94, 1.7495),
        (-20.65, d5, None),  # 5
        (-7.52, 0.7, 1.7),
        (6.7, 0.79, None),
        (15.48, 1.44, 1.7552),
        (-23.46, d9, None),
        (INF, 0.1, None),  # 10
        (30.4, 1.13, 1.4875),
        (-46.25, d12, None),
        (6.31, 3.07, 1.4875),
        (-11.54, 0.1, None),
        (8.32, 1.95, 1.5163),  # 15
        (-21.14, 1.89, 1.7282),
        (4.0, d17, None),
        (12.33, 1.53, 1.6031),
        (-14.86, d19, None),
        (INF, 0.0, None),  # 20
        (INF, 0.1, 1.5163),
        (INF, 0.6, None),
        (INF, 0.5, 1.5163),
        (INF, 1.04, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7123425B2/embodiment-1")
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
