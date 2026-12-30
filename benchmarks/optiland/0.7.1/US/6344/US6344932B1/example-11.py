"""Zoom lens, 9 elements, 1 to 9.67 mm, f/1.66 to 2.64. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (0.14, 2.81, 1.16, 0.61, 0.744252),
    2: (2.16, 0.79, 0.5, 1.27, 0.728156),
    3: (2.54, 0.41, 1.31, 0.46, 0.727801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.27485, -0.263801, -0.139634, 0.833755, 1.04156, -4.78477),
    12: (-1.63532, 0.0335578, 0.000990614, -0.00164167, 0.000811602, 0.0),
    13: (4.48405, 0.017435, 0.0100442, -0.010525, 0.00404932, 0.0),
    16: (-10.8156, 0.136681, -0.10267, -0.00955943, 0.122717, -0.0929676),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (7.738, 0.19, 1.84666),  # 1
        (3.741, 0.97, 1.696797),
        (-44.204, 0.05, None),
        (3.336, 0.63, 1.696797),
        (8.737, d5, None),  # 5
        (5.853, 0.14, 1.882997),
        (1.073, 0.49, None),
        (-1.364, 0.26, 1.66532),
        (1.484, 0.39, 1.84666),
        (92.521, d10, None),  # 10
        (INF, 0.22, None),
        (1.321, 0.92, 1.583126),
        (-5.445, 0.04, None),
        (2.001, 0.15, 1.92286),
        (1.161, d15, None),  # 15
        (1.979, 0.5, 1.51633),
        (-6.534, d17, None),
        (INF, 0.44, 1.5168),
        (INF, 0.18, 1.55232),
        (INF, 0.21, 1.55671),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-11")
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
