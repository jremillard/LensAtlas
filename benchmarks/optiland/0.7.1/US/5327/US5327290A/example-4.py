"""Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 7.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (21.5, 8.729491),
    2: (15.201, 25.8251),
    3: (11.0, 50.92446),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.0803, 1.7237e-05, 6.3541e-08, -4.7391e-10, -2.0451e-12, -6.07e-15),
    4: (-0.01304, 2.8086e-05, -7.3078e-08, -6.7526e-10, -8.2633e-12, -1.9752e-13),
    6: (-1.2209, 7.1791e-06, -1.0362e-08, 4.0625e-10, 3.241e-12, -5.3636e-14),
    8: (-0.29006, 3.0809e-05, -1.4938e-07, 1.9104e-10, 6.6289e-12, -3.1809e-14),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (23.272, 1.8, 1.5168),  # 1
        (151.188, 3.343, None),
        (-16.213, 1.0, 1.77551),
        (-99.027, 6.125, None),
        (47.993, 3.5, 1.5168),  # 5
        (-13.288, 2.0, None),
        (INF, d7, None),
        (-29.261, 1.044, 1.7495),
        (59.197, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-4")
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
