"""Zoom lens, 10 elements, 1 to 9.67 mm, f/1.66 to 2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (0.14, 2.7, 1.25, 0.61, 0.50323),
    2: (2.07, 0.77, 0.6, 1.27, 0.498313),
    3: (2.44, 0.4, 1.41, 0.45, 0.498479),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.93171, -0.314991, 0.05301, 0.665463, -0.705042, -0.724496),
    12: (-1.85899, 0.0404932, 0.00268019, -0.002515, -0.000184509, 0.0),
    13: (-2.33744, 0.00275525, 0.0233213, -0.0189844, 0.00465385, 0.0),
    16: (-8.24578, 0.0886244, -0.061889, -0.0111389, 0.101043, -0.0837487),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (7.307, 0.19, 1.84666),  # 1
        (3.557, 0.98, 1.696797),
        (-44.962, 0.05, None),
        (3.356, 0.62, 1.696797),
        (9.34, d5, None),  # 5
        (6.253, 0.14, 1.882997),
        (1.089, 0.47, None),
        (-1.361, 0.26, 1.66532),
        (1.41, 0.42, 1.84666),
        (19.083, d10, None),  # 10
        (INF, 0.22, None),
        (1.326, 0.9, 1.58313),
        (-6.127, 0.04, None),
        (1.942, 0.15, 1.84666),
        (1.168, d15, None),  # 15
        (2.116, 0.72, 1.58313),
        (-1.94, 0.14, 1.84666),
        (-4.214, d18, None),
        (INF, 0.82, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-1")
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
