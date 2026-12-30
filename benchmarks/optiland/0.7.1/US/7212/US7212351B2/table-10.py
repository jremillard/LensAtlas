"""Zoom lens, 6 elements, 6.456 to 18.55 mm, f/3.16 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (10.658, 5.941, 1.574),
    2: (5.129, 4.441, 6.635),
    3: (0.441, 4.483, 11.599),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00053086, -3.2502e-05, 2.0814e-06, -1.2613e-07),
    9: (0.0, -0.0014389, 9.2876e-05, 1.9238e-05, 0.0),
    10: (0.0, 0.0017222, 0.0001083, 1.1592e-05, 3.9738e-07),
    11: (-3.4344, 0.00016615, -0.00015432, 2.3481e-05, -2.2777e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (73.661, 1.0, 1.883),  # 1
        (5.028, 1.169, None),
        (11.374, 1.9, 1.79491),
        (-150.535, d4, None),
        (INF, 0.0, None),  # 5
        (4.83, 2.3, 1.497),
        (-6.741, 0.7, 1.90366),
        (-15.751, 0.347, None),
        (-6.192, 1.953, 1.497),
        (-4.358, d10, None),  # 10
        (-17.517, 1.0, 1.52542),
        (14.588, d12, None),
        (INF, 0.86, 1.53996),
        (INF, 0.27, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.7, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212351B2/table-10")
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
