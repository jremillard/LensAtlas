"""Zoom lens, 8 elements, 6.62 to 31.84 mm, f/3.94 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d13, d15
    1: (0.66, 15.44, 4.14, 4.04),
    2: (5.57, 8.02, 8.61, 5.47),
    3: (11.58, 1.75, 13.26, 7.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.897, -1.34975e-05, 6.72501e-07, -5.17799e-09, 1.54082e-10),
    2: (-5.646, 1.91043e-06, 1.45719e-06, -2.03335e-08, 2.99184e-10),
    3: (-2.963, 0.000402597, -6.27977e-06, -4.44357e-09, 7.81851e-10),
    4: (-0.617, 0.000429831, 1.14997e-05, -1.28838e-07, -1.00872e-08),
    8: (-0.396, -0.000500977, 9.08503e-06, -1.75461e-06, 9.60499e-08),
}  # fmt: skip


def rows(d2, d6, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (22.742, 3.35, 1.497),  # 1
        (-47.3, d2, None),
        (-21.35, 0.78, 1.8061),
        (6.062, 1.48, None),
        (8.57, 1.72, 1.92286),  # 5
        (14.739, d6, None),
        (INF, -0.21, None),
        (6.141, 1.43, 1.6935),
        (-22.532, 0.62, None),
        (8.223, 1.77, 1.64943),  # 10
        (27.848, 0.01, 1.56384),
        (27.848, 0.5, 1.93936),
        (4.049, d13, None),
        (15.568, 2.11, 1.71575),
        (-46.256, d15, None),  # 15
        (INF, 0.81, 1.54771),
        (INF, 0.57, None),
        (INF, 0.47, 1.51633),
        (INF, 0.6, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7576927B2/example-4")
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
