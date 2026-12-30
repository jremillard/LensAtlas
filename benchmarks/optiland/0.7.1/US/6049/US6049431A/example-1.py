"""Zoom lens, 10 elements, 1 to 12.09 mm, f/1.85 to 2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (0.34, 5.47, 1.64, 0.777624),
    2: (4.36, 1.45, 0.39, 2.03256),
    3: (5.49, 0.31, 1.07, 1.367563),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.886, -0.0001887, -0.0001544, -0.0001929, 3.988e-05),
    21: (-4.76, -0.01017, -0.002201, -0.002286, 0.0004801),
}  # fmt: skip


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (24.714, 0.64, 1.84666),  # 1
        (8.471, 1.2, None),
        (9.116, 2.0, 1.51633),
        (-98.727, 0.06, None),
        (11.897, 1.03, 1.603112),  # 5
        (110.967, 0.06, None),
        (6.887, 0.91, 1.772499),
        (16.247, d8, None),
        (21.688, 0.18, 1.882997),
        (1.847, 0.85, None),  # 10
        (-2.83, 0.18, 1.696797),
        (3.062, 0.27, None),
        (3.822, 0.48, 1.84666),
        (-30.395, d14, None),
        (INF, 0.33, None),  # 15
        (3.223, 0.67, 1.583126),
        (-11.919, d17, None),
        (3.737, 0.21, 1.84666),
        (1.583, 0.04, None),
        (1.722, 0.94, 1.583126),  # 20
        (-4.363, 1.21, None),
        (INF, 1.17, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6049431A/example-1")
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
