"""Zoom lens, 13 elements, 1 to 16.17 mm, f/1.65 to 2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24, d30
    1: (0.17, 7.84, 4.29, 0.71, 0.294711),
    2: (6.51, 1.5, 3.37, 1.62, 0.297391),
    3: (7.72, 0.29, 4.34, 0.66, 0.291275),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-0.221619, -0.00481032, 0.000205513, -2.71163e-05, 4.18003e-06),
    20: (7.40348, -0.00343416, -0.000313052, 2.96948e-05, -1.47558e-05),
}  # fmt: skip


def rows(d5, d13, d19, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (13.653, 0.3, 1.84666),  # 1
        (7.523, 0.97, 1.603112),
        (-416.748, 0.04, None),
        (7.316, 0.58, 1.696797),
        (19.439, d5, None),  # 5
        (10.083, 0.16, 1.882997),
        (1.603, 0.5, None),
        (-60.854, 0.16, 1.51633),
        (7.974, 0.28, None),
        (-3.479, 0.16, 1.696797),  # 10
        (15.758, 0.09, None),
        (4.958, 0.41, 1.84666),
        (-10.601, d13, None),
        (INF, 0.57, None),
        (-5.867, 0.14, 1.834807),  # 15
        (6.863, 0.32, 1.761821),
        (23.981, 0.12, None),
        (6.517, 0.85, 1.583126),
        (-4.157, d19, None),
        (7.052, 0.51, 1.583126),  # 20
        (-41.343, 0.03, None),
        (5.242, 0.18, 1.84666),
        (2.897, 0.96, 1.48749),
        (-7.764, d24, None),
        (INF, 0.35, 1.51633),  # 25
        (INF, 0.71, None),
        (INF, 0.24, 1.55),
        (INF, 3.54, 1.58913),
        (INF, 0.43, 1.52),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084722A/example-4")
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
