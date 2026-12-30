"""Zoom lens, 6 elements, 28.5 to 102.4 mm, f/4.1 to 8.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (14.5, 15.149, 7.900714),
    2: (6.5, 7.388, 32.257967),
    3: (2.0, 2.2, 77.743288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00028924, 3.5957e-06, -2.1747e-08, 7.1141e-11, -9.7643e-14),
    2: (0.0, -0.00029376, 4.1997e-06, -2.6991e-08, 1.0207e-10, -1.2441e-13),
    7: (0.0, -2.5981e-05, -2.923e-07, 1.5188e-08, -5.3736e-12, -1.7459e-12),
    8: (0.0, 1.6286e-05, -6.0871e-07, 2.296e-08, -2.6662e-11, -2.9724e-12),
    10: (0.0, 0.00011827, -5.9324e-08, 5.5447e-08, -6.5625e-10, 1.8762e-12),
    11: (0.0, 0.00010287, 5.9974e-07, 8.2675e-09, 4.3851e-10, -4.3672e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-621.118, 1.4, 1.7545),  # 1
        (29.169, 1.0, None),
        (24.63, 2.2, 1.84666),
        (33.016, d4, None),
        (16.674, 1.8, 1.8335),  # 5
        (12.065, 1.0, None),
        (13.884, 4.7, 1.5817),
        (-23.266, 1.0, None),
        (INF, d9, None),
        (-28.494, 2.8, 1.84666),  # 10
        (-21.086, 3.3, None),
        (-15.361, 1.1, 1.67),
        (1528.748, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5455714A/embodiment-1")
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
