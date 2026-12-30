"""Zoom lens, 14 elements, 1 to 4.71 mm, f/2.47 to 4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d22, d27
    1: (0.13, 2.55, 0.82, 0.6669786),
    2: (1.71, 1.32, 1.89, 0.5872895),
    3: (4.24, 0.3, 3.08, 0.5260953),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (10.1253, -0.00706875, -0.0252368, 0.0256657, -0.0327006),
    15: (-0.481691, -0.00592118, 0.00595247, -0.0124807, 0.0203412),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (7.966, 0.24, 1.84666),  # 1
        (5.275, 0.76, 1.48749),
        (49.266, 0.03, None),
        (6.732, 0.47, 1.696797),
        (23.986, d5, None),  # 5
        (4.391, 0.15, 1.772499),
        (1.32, 0.59, None),
        (-4.289, 0.12, 1.743997),
        (2.223, 0.24, None),
        (3.619, 0.4, 1.84666),  # 10
        (-7.062, 0.11, None),
        (-2.602, 0.11, 1.48749),
        (-6.6, d13, None),
        (INF, 0.11, None),
        (1.388, 0.54, 1.8061),  # 15
        (-8.832, 0.36, 1.701536),
        (1.287, 0.19, None),
        (28.474, 0.11, 1.84666),
        (1.109, 0.54, 1.701536),
        (-4.886, 0.51, None),  # 20
        (2.849, 0.47, 1.51633),
        (-5.357, d22, None),
        (2.474, 0.47, 1.696797),
        (-8.219, 0.12, 1.84666),
        (10.966, 0.27, None),  # 25
        (INF, 0.4, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6931207B2/example-4")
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
