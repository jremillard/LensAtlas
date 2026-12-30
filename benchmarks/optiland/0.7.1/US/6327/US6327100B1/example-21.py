"""Zoom lens, 8 elements, 38.911 to 131.094 mm, f/4.34 to 11.86. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d10, d16
    1: (2.0, 2.26033, 9.0, 7.118948),
    2: (10.41885, 1.15781, 4.00982, 25.590647),
    3: (14.7653, 2.34714, 0.95, 56.320645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.0637e-06, 2.1306e-09, 1.0394e-09, -1.202e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 7.8963e-05, -1.233e-07, 2.0248e-09, -1.3898e-11),
    11: (0.0, 8.889e-05, 6.3801e-07, -7.8462e-09, -4.377e-11),
    15: (0.0, 2.1323e-05, 7.9708e-08, -1.2854e-08, 4.1007e-11),
}  # fmt: skip


def rows(d4, d7, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (14.6969, 2.0, 1.51693),  # 1
        (-62.3828, 0.1, None),
        (-64.9369, 1.0, 1.79441),
        (51.6467, d4, None),
        (-30.8971, 0.8975, 1.498),  # 5
        (210.4975, 1.0453, None),
        (INF, d7, None),
        (18.6356, 5.6801, 1.84476),
        (10.717, 4.5319, 1.57302),
        (-17.2268, d10, None),  # 10
        (-11.704, 0.5, 1.7725),
        (398.6733, 0.354, None),
        (-234.3182, 4.7272, 1.72825),
        (-14.4914, 0.4037, None),
        (-12.8026, 1.5, 1.67114),  # 15
        (-76.9428, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-21")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
