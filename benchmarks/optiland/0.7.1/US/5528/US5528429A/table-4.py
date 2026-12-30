"""Zoom lens, 6 elements, 39.3 to 102.1 mm, f/3.62 to 9.02. Optiland 0.7.1.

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
    1: (1.5, 15.221, 7.641396),
    2: (7.505, 9.216, 21.78974),
    3: (14.647, 2.074, 64.177983),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 0.0, 8.0817e-06, 0.0, 4.7524e-08, 0.0, -9.0286e-11, 0.0, -3.5563e-12, 0.0, 4.0562e-15, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, -0.00012769, 0.0, -1.0537e-06, 0.0, 1.869e-09, 0.0, 7.1924e-11, 0.0, -1.5257e-12, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -0.00010173, 0.0, -1.4103e-06, 0.0, 2.4573e-08, 0.0, -2.1112e-10, 0.0, -1.6323e-12, 0.0, 6.5829e-16, 0.0, 5.8947e-17),
    10: (0.0, -0.00046759, 0.00024869, -4.1484e-05, 4.4842e-06, 7.5332e-08, -4.5065e-08, -4.2511e-10, 3.3778e-10, 7.9128e-12, -2.0491e-12, 6.0303e-16, 6.4064e-16, 1.0109e-16, 1.1619e-17),
    11: (0.0, -0.00041109, 0.0001445, -1.1422e-05, -2.4553e-07, 4.0954e-08, 4.2801e-08, -6.7605e-09, 1.1349e-10, 3.0611e-11, -1.4557e-12, -1.5678e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-28.31, 1.5, 1.80741),  # 1
        (-34.946, 1.5, None),
        (40.812, 2.0, 1.5168),
        (92.711, d4, None),
        (22.815, 2.5, 1.84506),  # 5
        (18.596, 3.865, None),
        (223.647, 4.9, 1.51728),
        (-14.626, 2.2, None),
        (INF, d9, None),
        (-25.824, 2.733, 1.5834),  # 10
        (-21.854, 4.371, None),
        (-14.698, 1.0, 1.67),
        (-116.707, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528429A/table-4")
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
