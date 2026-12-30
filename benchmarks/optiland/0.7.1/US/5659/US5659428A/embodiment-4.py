"""Zoom lens, 6 elements, 28.7 to 77.5 mm, f/3.6 to 8.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d12
    1: (19.04, 9.725, 9.457873),
    2: (13.941, 3.962, 30.472528),
    3: (4.052, 3.6, 45.240509),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    7: (0.0, 0.0, 0.00041138, 0.0, 1.6208e-06, 0.0, -3.5351e-08, 0.0, -3.2191e-10, 0.0, 0.0),
    8: (0.0, 0.0, 0.00051772, 0.0, 4.1869e-06, 0.0, 3.0548e-08, 0.0, 1.4342e-10, 0.0, 0.0),
    9: (0.0, 5.5964e-05, 5.7015e-05, -1.6593e-06, -3.1963e-07, -3.4509e-08, 4.0595e-08, -2.1819e-09, -9.9837e-11, -1.5082e-12, 7.9424e-13),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-162.844, 1.0, 1.801),  # 1
        (18.91, 1.131, None),
        (21.538, 5.0, 1.8075),
        (85.222, d4, None),
        (8.644, 5.0, 1.48749),  # 5
        (-26.098, 0.627, None),
        (-12.255, 2.8, 1.7569),
        (-23.577, d8, None),
        (-19.973, 3.35, 1.5834),
        (-15.799, 4.6, None),  # 10
        (-10.0, 1.0, 1.618),
        (-50.713, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5659428A/embodiment-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
