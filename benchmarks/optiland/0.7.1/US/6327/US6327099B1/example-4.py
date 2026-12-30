"""Zoom lens for compact cameras, 9 elements, 31.31 to 147.41 mm, f/4.6 to 13.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d11, d17, d19
    1: (2.0, 2.0, 3.04, 13.88, 6.762007),
    2: (12.17, 5.06, 10.08, 6.84, 28.11557),
    3: (23.93, 8.41, 14.84, 2.08, 64.85361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 2.96091e-06, 5.72323e-08, 3.83038e-09, 6.4213e-11),
    17: (0.0, 0.00010571, 8.0308e-07, 1.95935e-08, 3.36025e-11),
    18: (0.0, 0.000113551, 2.1559e-07, 5.61739e-09, 3.96304e-11),
}  # fmt: skip


def rows(d4, d10, d11, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.942, 2.77, 1.563839),  # 1
        (-458.941, 0.32, None),
        (-81.0, 1.2, 1.846659),
        (75.003, d4, None),
        (156.08, 1.0, 1.6747),  # 5
        (23.744, 0.08, None),
        (24.869, 1.66, 1.846659),
        (39.288, 1.02, None),
        (25.38, 2.5, 1.701536),
        (-226.198, d10, None),  # 10
        (INF, d11, None),
        (-9.411, 1.0, 1.882997),
        (-51.089, 0.2, None),
        (31.158, 3.39, 1.48749),
        (-10.568, 0.2, None),  # 15
        (108.572, 2.49, 1.583126),
        (-18.011, d17, None),
        (-12.46, 2.5, 1.6747),
        (134.96, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327099B1/example-4")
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
