"""Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.75-4.93, table 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19
    1: (16.998, 4.65, 1.2, 2.424308),
    2: (6.722, 9.969, 1.278, 2.391706),
    3: (0.8, 19.257, 1.365, 2.356138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.689155, -0.000385337, -1.18548e-05, 3.3709e-07, -1.71152e-08),
    8: (-0.275623, -9.39764e-05, 6.06321e-07, -1.07678e-07, 1.37704e-09),
    13: (0.0, -3.98965e-05, 1.914e-06, -4.94309e-07, 6.45013e-08),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (17.504, 1.2, 1.7725),  # 1
        (5.605, 2.232, None),
        (24.225, 1.1, 1.60602),
        (9.563, 2.361, None),
        (14.726, 2.2, 1.74077),  # 5
        (63.688, d6, None),
        (INF, 1.5, None),
        (8.944, 2.0, 1.66549),
        (INF, 1.252, None),
        (10.015, 2.227, 1.6968),  # 10
        (37.148, 0.98, 1.80518),
        (5.577, 1.016, None),
        (18.019, 1.8, 1.60602),
        (-38.568, d14, None),
        (22.249, 0.6, 1.69895),  # 15
        (11.476, 1.9, 1.6968),
        (-91.91, d17, None),
        (INF, 2.26, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6925253B2/table-10")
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
