"""Zoom lens, 17 elements, 7.35 to 74.5 mm, f/3.61 to 5.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d14, d24, d30, d34
    1: (1.2034, 11.9674, 3.6796, 1.0307, 1.829904),
    2: (18.4348, 3.9193, 1.535, 17.3639, 1.830366),
    3: (29.9784, 0.9997, 0.9995, 25.3742, 1.830866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-5.8424, 3.9245e-05, -1.951e-07, -6.6908e-10, 8.2471e-12),
    21: (9.1239, 0.00013994, 2.2451e-06, 0.0, 0.0),
    27: (3.5818, 0.00020696, 1.5336e-06, -2.6032e-09, 0.0),
}  # fmt: skip


def rows(d5, d14, d24, d30, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (66.0312, 2.0, 1.85026),  # 1
        (31.8482, 7.5, 1.49782),
        (-334.7078, 0.1, None),
        (29.6663, 4.3, 1.603001),
        (145.0, d5, None),  # 5
        (70.0, 0.15, 1.55389),
        (65.0, 1.0, 1.816),
        (6.8112, 3.5, None),
        (-18.202, 0.9, 1.816),
        (18.202, 0.1, None),  # 10
        (12.3957, 3.1, 1.84666),
        (-14.2739, 0.4, None),
        (-10.6946, 0.9, 1.816),
        (54.4104, d14, None),
        (INF, 0.4, None),  # 15
        (13.3744, 2.1, 1.603001),
        (-16.9957, 0.1, None),
        (18.4782, 2.2, 1.49782),
        (-9.1902, 0.8, 1.834),
        (-74.5494, 1.8, None),  # 20
        (-22.5435, 0.9, 1.773766),
        (13.0325, 1.5, 1.805181),
        (32.334, 1.0, None),
        (INF, d24, None),
        (15.033, 0.9, 1.755199),  # 25
        (10.3663, 2.8, 1.487489),
        (-21.4146, 7.0, None),
        (26.3962, 2.1, 1.51633),
        (-38.4909, 0.9, 1.755199),
        (-141.0271, d30, None),  # 30
        (INF, 10.0, 1.51633),
        (INF, 0.5, None),
        (INF, 1.8, 1.54437),
        (INF, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8498051B2/example-2")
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
