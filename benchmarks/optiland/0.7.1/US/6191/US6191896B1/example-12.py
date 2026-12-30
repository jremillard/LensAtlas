"""Zoom lens, 6 elements, 6.05 to 17.89 mm, f/2.85 to 4.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (13.77, 1.86, 5.44, 1.000594),
    2: (4.34, 1.13, 10.59, 1.007853),
    3: (0.8, 0.8, 16.47, 1.01053),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00016303, 2.55415e-06, -5.31262e-08, 7.90668e-10),
    11: (0.0, 0.00138834, -7.79295e-05, 3.03118e-05, -2.9898e-06),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-72.419, 1.3, 1.72874),  # 1
        (5.808, 0.93, None),
        (7.198, 1.8, 1.84803),
        (13.0, d4, None),
        (6.267, 2.2, 1.685748),  # 5
        (-43.246, 0.8, None),
        (INF, 1.2, None),
        (-7.776, 1.5, 1.846659),
        (65.507, d9, None),
        (8.656, 2.0, 1.583126),  # 10
        (-23.048, d11, None),
        (25.7, 1.5, 1.847),
        (INF, 0.2, None),
        (INF, 3.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191896B1/example-12")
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
