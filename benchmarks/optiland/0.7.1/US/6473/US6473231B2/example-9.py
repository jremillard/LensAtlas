"""Zoom lens, 14 elements, 1 to 11.79 mm, f/1.65 to 2.85. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d20, d30
    1: (0.17, 4.78, 2.35, 1.044854),
    2: (3.63, 1.33, 1.6, 1.786789),
    3: (4.6, 0.35, 2.36, 1.039906),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.331301, -0.000515009, 9.55288e-05, 0.0),
    20: (5.35769, 0.00425451, 0.00039687, 0.000119474),
    21: (-0.505051, -0.0025729, 0.000142977, -7.66155e-06),
}  # fmt: skip


def rows(d5, d13, d20, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (9.974, 0.33, 1.84666),  # 1
        (5.521, 1.32, 1.603112),
        (-369.252, 0.04, None),
        (5.752, 0.78, 1.696797),
        (20.226, d5, None),  # 5
        (8.4, 0.19, 1.882997),
        (1.587, 0.74, None),
        (-3.274, 0.14, 1.834807),
        (-37.214, 0.11, None),
        (2.691, 0.58, 1.84666),  # 10
        (-5.145, 0.05, None),
        (-3.416, 0.14, 1.772499),
        (3.822, d13, None),
        (INF, 0.71, None),
        (-2.929, 0.19, 1.6779),  # 15
        (17.608, 0.49, 1.698947),
        (-6.475, 0.24, None),
        (9.699, 0.16, 1.84666),
        (6.493, 0.71, 1.58913),
        (-5.919, d20, None),  # 20
        (4.974, 0.64, 1.583126),
        (-13.664, 0.04, None),
        (5.735, 0.19, 1.84666),
        (2.719, 1.04, 1.48749),
        (-7.127, 0.47, None),  # 25
        (INF, 0.33, 1.51633),
        (INF, 0.33, 1.55232),
        (INF, 0.18, 1.55671),
        (INF, 3.29, 1.58913),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473231B2/example-9")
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
