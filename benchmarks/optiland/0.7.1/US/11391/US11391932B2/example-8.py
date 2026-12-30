"""Zoom lens, 19 elements, 5.11 to 153.22 mm, f/1.65 to 4.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d16, d17, d27, d30, d33
    1: (0.65, 42.61, 6.25, 8.44, 2.18, 5.382126),
    2: (34.11, 9.15, 1.83, 9.84, 5.2, 5.380254),
    3: (41.46, 1.8, 2.1, 2.59, 12.17, 5.364683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.284359, -1.71831e-05, -5.22903e-07, 9.41514e-09, -3.89442e-11),
    21: (0.0, 4.20313e-05, -5.69056e-07, 1.20174e-08, -5.57479e-11),
}  # fmt: skip


def rows(d8, d16, d17, d27, d30, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (217.866, 1.47, 1.804),  # 1
        (42.798, 7.16, 1.43875),
        (-173.217, 0.15, None),
        (71.135, 1.33, 1.6968),
        (50.173, 4.64, 1.497),  # 5
        (-970.325, 0.15, None),
        (36.504, 5.48, 1.497),
        (10848.037, d8, None),
        (71.676, 0.73, 1.804),
        (8.753, 3.52, None),  # 10
        (-687.005, 0.55, 1.804),
        (19.289, 3.08, None),
        (-14.702, 0.55, 1.6968),
        (-31.854, 0.1, None),
        (31.397, 3.35, 1.85478),  # 15
        (-38.207, d16, None),
        (INF, d17, None),
        (22.932, 1.37, 1.497),
        (38.261, 9.59, None),
        (36.729, 4.49, 1.58313),  # 20
        (-22.288, 0.55, None),
        (-21.07, 0.6, 1.74951),
        (41.308, 4.37, 1.497),
        (-26.538, 0.15, None),
        (22.444, 4.49, 1.497),  # 25
        (-16.225, 0.5, 1.6968),
        (-22.452, d27, None),
        (33.84, 0.85, 1.95906),
        (-328.347, 0.5, 1.91082),
        (7.117, d30, None),  # 30
        (10.849, 3.65, 1.60311),
        (-14.415, 0.5, 1.80518),
        (-21.267, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11391932B2/example-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
