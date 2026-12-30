"""Zoom lens, 7 elements, 6.72 to 32.86 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d2, d6, d12, d14
    1: (1.01, 10.05, 2.3, 3.98),
    2: (3.01, 6.77, 3.01, 5.22),
    3: (4.9, 4.3, 4.26, 6.5),
    4: (7.02, 2.76, 8.47, 5.95),
    5: (8.36, 1.0, 13.69, 6.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (4.1, 3.82385e-05, -1.7791e-06, 5.04624e-08, -6.87111e-10, 0.0),
    2: (-11.082, 1.87893e-05, -6.86108e-07, 2.91543e-08, -4.86383e-10, 0.0),
    3: (-16.614, -0.000434117, -9.15619e-06, 1.71947e-06, -5.96164e-08, 6.34755e-10),
    4: (-0.771, 0.00202655, -0.000176117, 1.00471e-05, -2.01162e-07, -1.41873e-09),
    10: (0.453, 0.00365177, 0.000105456, 2.85132e-05, 3.05422e-06, 0.0),
    13: (0.146, -5.24908e-05, 2.38424e-06, -9.36868e-08, 1.71014e-09, 0.0),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (24.417, 3.0, 1.497),  # 1
        (-22.1, d2, None),
        (-9.247, 0.9, 1.8061),
        (6.052, 0.94, None),
        (7.836, 1.8, 1.92286),  # 5
        (16.764, d6, None),
        (INF, 0.1, None),
        (4.572, 3.9, 1.72916),
        (-14.332, 0.9, 1.84666),
        (12.814, 0.7, None),  # 10
        (26.959, 1.02, 1.84666),
        (14.999, d12, None),
        (11.941, 1.9, 1.84666),
        (28.471, d14, None),
        (INF, 0.5, 1.54771),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764439B2/lens-table-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
