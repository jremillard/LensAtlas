"""Zoom lens, 8 elements, 2.93 to 7.63 mm, f/1.03 to 1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d16, d18
    1: (11.26, 8.01, 1.0, 4.071268),
    2: (1.83, 0.7, 8.31, 4.070218),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (-0.0903717, -0.000278287, 0.0003042504, -8.593563e-05, 6.829582e-06, 2.018911e-06, -1.947234e-07, -2.039004e-08, -1.69177e-09),
    12: (0.0, -0.0004038494, 0.001130303, -0.0002087437, 3.527649e-05, 1.626573e-06, -5.958696e-07, -4.149633e-08, 3.779334e-09),
}  # fmt: skip


def rows(d7, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (33.317, 0.75, 1.834),  # 1
        (10.087, 0.855, None),
        (13.533, 0.7, 1.834),
        (6.363, 4.256, None),
        (-14.084, 1.064, 1.69895),  # 5
        (10.468, 2.842, 1.92286),
        (-58.89, d7, None),
        (INF, d8, None),
        (10.23, 5.324, 1.48749),
        (-54.617, 0.1, None),  # 10
        (10.274, 3.124, 1.58913),
        (INF, 0.793, None),
        (-276.785, 0.75, 1.92286),
        (11.659, 0.682, None),
        (19.082, 3.802, 1.58913),  # 15
        (-11.255, d16, None),
        (INF, 4.0, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989941B2/embodiment-2-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
