"""Zoom lens, 13 elements, 1 to 9.5 mm, f/1.85 to 2.41. Optiland 0.7.1.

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
    1: (0.17, 3.7, 1.2, 0.7, 0.2514859),
    2: (2.81, 1.06, 0.61, 1.29, 0.2572872),
    3: (3.31, 0.56, 1.13, 0.77, 0.2714801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-2.78551, 0.0796262, -0.00926559, -0.0073243, 0.00995008, 0.0),
    13: (-25216.4, 0.0219111, -0.004009, 0.0160193, -3.52999e-05, 0.0),
    16: (-13.7912, 0.152088, -0.0391705, -0.2285, 0.394277, -0.197608),
}  # fmt: skip


def rows(d5, d10, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (10.222, 0.32, 1.84666),  # 1
        (4.969, 1.79, 1.696797),
        (-70.432, 0.05, None),
        (4.232, 0.9, 1.696797),
        (10.787, d5, None),  # 5
        (9.382, 0.19, 1.882997),
        (1.216, 0.59, None),
        (-1.6, 0.19, 1.751127),
        (1.484, 0.68, 1.84666),
        (-5.975, d10, None),  # 10
        (INF, 0.35, None),
        (1.542, 0.95, 1.583126),
        (-64.251, 0.05, None),
        (1.898, 0.21, 1.84666),
        (1.251, d15, None),  # 15
        (2.091, 0.95, 1.583126),
        (-1.61, 0.19, 1.84666),
        (-3.873, d18, None),
        (INF, 0.62, 1.5168),
        (INF, 0.29, 1.55232),  # 20
        (INF, 0.19, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6751029B2/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
