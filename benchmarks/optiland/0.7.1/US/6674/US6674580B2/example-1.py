"""Zoom lens, 13 elements, 1 to 9.68 mm, f/1.66 to 2.91. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d18, d22
    1: (0.13, 1.58, 1.22, 0.53, 0.8560137),
    2: (2.62, 0.37, 0.57, 1.17, 0.8565236),
    3: (3.09, 0.15, 1.35, 0.39, 0.8432784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (2.75833, 0.275389, -0.0478234, 1.40485, 6.15468, -8.31155),
    12: (-1.42268, 0.013232, 0.00466899, 0.00296338, 0.00482698, 0.0),
    13: (-21.4049, -0.00692318, 0.00855695, 0.0125472, -2.70422e-05, 0.0),
    16: (-7.31922, 0.0345944, 0.00698642, 0.00428867, -0.0531229, 0.0564814),
}  # fmt: skip


def rows(d5, d10, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (8.746, 0.2, 1.84666),  # 1
        (3.974, 0.88, 1.696797),
        (-30.436, 0.04, None),
        (3.364, 0.59, 1.696797),
        (7.362, d5, None),  # 5
        (4.873, 0.12, 1.882997),
        (0.842, 0.44, None),
        (-1.166, 0.27, 1.66532),
        (1.368, 0.35, 1.84666),
        (-15.923, d10, None),  # 10
        (INF, 0.17, None),
        (1.319, 0.81, 1.583126),
        (-4.518, 0.04, None),
        (1.611, 0.13, 1.92286),
        (1.136, d15, None),  # 15
        (2.418, 0.6, 1.583126),
        (-1.785, 0.12, 1.92286),
        (-2.952, d18, None),
        (INF, 0.38, 1.5168),
        (INF, 0.15, 1.55232),  # 20
        (INF, 0.18, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6674580B2/example-1")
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
