"""Zoom lens, 12 elements, 14.55 to 140.01 mm, f/3.6 to 4.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d23
    1: (0.778, 23.682, 7.181, 12.118, 28.650302),
    2: (22.603, 6.989, 13.277, 3.325, 50.382984),
    3: (45.158, 0.1, 21.412, 0.1, 50.957893),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.1577e-05, 2.5463e-08, 8.1116e-11, 0.0),
    8: (0.0, -4.4549e-06, -9.637e-08, -1.2314e-09, 1.2357e-11),
    15: (0.0, -2.7369e-05, 1.2966e-08, 4.7574e-10, -4.451e-12),
    22: (0.0, 1.0579e-05, 1.8428e-08, 3.1382e-10, -1.4942e-13),
    23: (0.0, 1.6674e-05, 1.5129e-08, 4.1935e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (96.148, 1.5, 1.84666),  # 1
        (58.919, 8.6, 1.603),
        (-485.689, 0.1, None),
        (51.466, 5.0, 1.497),
        (154.194, d5, None),  # 5
        (181.666, 0.85, 1.801),
        (17.71, 5.989, None),
        (-35.508, 0.85, 1.67003),
        (19.375, 0.1, None),
        (19.051, 4.7, 1.84666),  # 10
        (-46.161, 1.83, None),
        (-17.851, 0.75, 1.741),
        (-234.238, d13, None),
        (INF, 1.021, None),
        (27.177, 3.75, 1.48749),  # 15
        (-27.602, d16, None),
        (-50.167, 0.65, 1.7725),
        (131.563, d18, None),
        (94.372, 4.115, 1.497),
        (-15.23, 0.6, 1.80518),  # 20
        (-23.459, 10.508, None),
        (43.472, 5.483, 1.60311),
        (-511.216, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-10")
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
