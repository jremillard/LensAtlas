"""Zoom lens, 6 elements, 37 to 77 mm, f/4.6 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (9.83, 14.2798),
    2: (3.87, 35.10265),
    3: (0.37, 60.57895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -7.379e-05, 2.331e-06, -2.573e-08, -1.012e-10, 1.198e-11, -1.005e-13),
    2: (0.0, -2.041e-05, 3.435e-06, -9.674e-08, 2.771e-09, -5.493e-11, 5.71e-13),
    4: (0.0, -1.814e-05, 2.117e-07, -1.381e-08, 1.838e-10, -9.057e-12, 1.396e-13),
    11: (-1.0, 9.443e-06, 9.63e-08, -8.402e-09, 1.818e-11, 7.571e-13, -4.016e-15),
    12: (-1.0, 2.147e-05, 3.209e-07, -1.556e-08, 2.916e-13, 1.723e-12, -8.507e-15),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-22.2, 1.7, 1.5949),  # 1
        (-20.62, 1.2, None),
        (INF, 5.44, None),
        (-21.97, 1.38, 1.5949),
        (66.89, 0.02, None),  # 5
        (71.02, 3.3, 1.4938),
        (-17.6, 0.1, None),
        (71.02, 3.3, 1.4938),
        (-17.6, d9, None),
        (-32.76, 3.39, 1.5949),  # 10
        (-14.05, 2.65, None),
        (-10.12, 3.0, 1.5387),
        (54.77, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315440A/example-4")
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
out["back_1"] = None  # this program cannot calculate it
out["back_2"] = None  # this program cannot calculate it
out["back_3"] = None  # this program cannot calculate it
print(json.dumps(out))
