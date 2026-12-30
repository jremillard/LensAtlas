"""Zoom lens, 15 elements, 1 to 15.42 mm, f/1.65 to 2.61. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d20, d33
    1: (0.16, 6.89, 3.5, 0.7148513),
    2: (5.31, 1.75, 2.49, 1.734182),
    3: (6.76, 0.3, 3.47, 0.7705396),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-1.5954, -0.00275872, 0.000279593, -0.000102196, 1.5198e-05),
}  # fmt: skip


def rows(d5, d13, d20, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (14.996, 0.3, 1.84666),  # 1
        (7.42, 1.01, 1.603112),
        (-55.755, 0.04, None),
        (6.528, 0.58, 1.696797),
        (16.528, d5, None),  # 5
        (6.618, 0.16, 1.882997),
        (1.639, 0.67, None),
        (-5.612, 0.14, 1.882997),
        (6.435, 0.11, None),
        (3.282, 0.55, 1.84666),  # 10
        (-4.917, 0.09, None),
        (-3.11, 0.14, 1.772499),
        (52.786, d13, None),
        (INF, 0.6, None),
        (-4.354, 0.14, 1.772499),  # 15
        (7.442, 0.44, 1.84666),
        (-12.275, 0.39, None),
        (12.057, 0.81, 1.583126),
        (-3.212, 0.17, 1.84666),
        (-4.966, d20, None),  # 20
        (7.169, 0.6, 1.583126),
        (-10.614, 0.03, None),
        (10.386, 0.18, 1.805181),
        (3.038, 0.74, 1.48749),
        (-68.69, 0.03, None),  # 25
        (5.18, 0.42, 1.60342),
        (18.977, 0.35, None),
        (INF, 0.35, 1.51633),
        (INF, 0.71, None),
        (INF, 0.24, 1.55),  # 30
        (INF, 3.54, 1.58913),
        (INF, 0.42, 1.52),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226130B1/example-1")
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
