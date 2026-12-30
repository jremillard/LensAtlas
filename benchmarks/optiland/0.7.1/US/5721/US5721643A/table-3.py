"""Zoom lens, 6 elements, 30.8 to 117 mm, f/3.6 to 10.2. Optiland 0.7.1.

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
    1: (2.09, 15.094, 5.572179),
    2: (23.828, 5.701, 35.569128),
    3: (29.844, 3.33, 56.888414),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -0.00012384, 0.0, -4.9649e-06, 0.0, 5.9053e-10, 0.0, 2.4701e-10, 0.0, -2.2903e-11, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -4.7795e-05, 0.0, -7.6169e-06, 0.0, 9.4915e-08, 0.0, -1.5989e-09, 0.0, -1.8444e-11, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -0.00056215, 0.00042957, -0.00010922, 1.3641e-05, 3.123e-07, -2.1337e-07, -2.3069e-09, 2.6746e-09, 7.3951e-11, -2.6053e-11, 1.0649e-14, 1.2293e-14, 2.4174e-15, 3.4775e-16),
    10: (0.0, -0.00057959, 0.00024716, -3.8955e-05, -1.5897e-06, 1.2966e-07, 2.3561e-07, -3.7356e-08, 6.6586e-11, 2.6185e-10, -1.1542e-11, 1.0745e-14, 1.4575e-15, -1.3274e-16, -4.1584e-17),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-22.929, 3.3, 1.834),  # 1
        (-38.018, 0.1, None),
        (99.191, 4.5, 1.48749),
        (-30.584, d4, None),
        (13.907, 1.75, 1.84666),  # 5
        (12.046, 1.95, None),
        (-68.673, 6.65, 1.48749),
        (-10.86, d8, None),
        (-36.743, 3.8, 1.5834),
        (-15.74, 1.65, None),  # 10
        (-10.902, 0.8, 1.8042),
        (-15603.054, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5721643A/table-3")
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
