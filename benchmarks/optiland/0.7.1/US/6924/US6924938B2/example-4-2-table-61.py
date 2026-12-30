"""Zoom lens of a digital camera, 12 elements, 7.697 to 33.102 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19, d21, d25
    1: (1.0, 13.637, 6.606, 4.661, 2.208, 3.090997),
    2: (7.575, 7.067, 3.358, 5.325, 5.862, 2.011314),
    3: (13.616, 1.02, 1.0, 4.438, 9.135, 1.960594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.282, -3.799e-06, -2.563e-09, -1.714e-10, 7.389e-13),
    6: (541.182, 6.866e-05, -7.206e-07, 2.18e-10, -2.017e-11),
    12: (-2.3, 0.0001074, -2.446e-06, 1.228e-07, -4.807e-09),
    14: (-1.588, -8.454e-05, 8.975e-07, -4.394e-08, 6.855e-10),
    20: (-1.184, -3.805e-05, -2.098e-06, 8.476e-08, -1.03e-09),
}  # fmt: skip


def rows(d5, d10, d13, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (47.161, 1.2, 1.84666),  # 1
        (23.691, 1.839, 1.62041),
        (38.33, 0.1, None),
        (18.603, 2.988, 1.72916),
        (524.119, d5, None),  # 5
        (184.692, 0.8, 1.834),
        (6.747, 2.418, None),
        (-14.187, 0.804, 1.48749),
        (9.514, 2.187, 1.80518),
        (216.27, d10, None),  # 10
        (INF, 1.033, None),
        (11.374, 1.293, 1.48749),
        (27.483, d13, None),
        (10.783, 2.744, 1.48749),
        (-17.861, 0.108, None),  # 15
        (16.243, 1.095, 1.923),
        (13.963, 1.483, 1.487),
        (20.0, 1.318, 1.923),
        (8.652, d19, None),
        (12.261, 5.116, 1.48749),  # 20
        (442.676, d21, None),
        (INF, 0.927, 1.54892),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-4-2-table-61")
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
