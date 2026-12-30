"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (21.216, 44.003958),
    2: (11.539, 54.691019),
    3: (4.5, 69.374331),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.3996e-05, -1.1664e-07, 3.7841e-09, -3.559e-11, 1.6451e-13),
    3: (0.0, -0.00011749, -3.9275e-07, -4.2481e-09, -3.5131e-11, 2.9834e-15),
    4: (0.0, -9.1674e-05, -5.2135e-08, -3.7133e-09, -2.4487e-13, 1.5003e-13),
    5: (0.0, -2.5231e-06, 2.4205e-07, -2.0384e-09, 1.1086e-11, 2.1595e-14),
    6: (0.0, 5.5329e-06, 2.2957e-07, -1.3147e-09, -2.3746e-11, 1.7962e-13),
    7: (0.0, -8.8146e-05, -4.1099e-07, -4.0488e-09, -4.7904e-11, -5.2478e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (487.322, 1.5, 1.7425),  # 1
        (20.782, 5.796, None),
        (-84.428, 4.189, 1.75),
        (-49.169, d4, None),
        (13.581, 6.964, 1.5817),  # 5
        (123.215, 5.45, None),
        (-157.005, 5.8, 1.8335),
        (91.621, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-21")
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
