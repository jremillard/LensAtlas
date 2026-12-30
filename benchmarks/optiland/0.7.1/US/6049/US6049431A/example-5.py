"""Zoom lens, 9 elements, 1 to 11.97 mm, f/2.05 to 2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d21
    1: (0.19, 5.14, 2.38, 1.051591),
    2: (3.97, 1.36, 0.81, 2.618956),
    3: (5.03, 0.3, 1.18, 2.25135),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.979, -0.0001431, -8.619e-05, -0.0002057, 5.746e-05),
    19: (-4.936, -0.008851, -0.001521, -0.002223, -0.000509),
}  # fmt: skip


def rows(d6, d12, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (14.414, 0.42, 1.922862),  # 1
        (7.987, 1.53, None),
        (10.014, 1.48, 1.603112),
        (-20.175, 0.06, None),
        (5.394, 0.76, 1.696797),  # 5
        (13.464, d6, None),
        (18.014, 0.18, 1.882997),
        (1.872, 0.68, None),
        (-2.487, 0.18, 1.696797),
        (3.299, 0.27, None),  # 10
        (3.871, 0.39, 1.84666),
        (55.825, d12, None),
        (INF, 0.33, None),
        (3.495, 0.67, 1.583126),
        (-16.835, d15, None),  # 15
        (3.411, 0.21, 1.84666),
        (1.602, 0.05, None),
        (1.738, 0.94, 1.583126),
        (-4.216, 1.21, None),
        (INF, 1.17, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6049431A/example-5")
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
