"""Zoom lens, 16 elements, 15.5 to 46.5 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

POSITIONS = {  # d5, d8, d10, d17, d20, d28
    1: (54.69, 0.62, 0.0, 17.47, 0.39, 40.006432),
    2: (22.82, 15.33, 17.17, 15.0, 2.86, 40.004809),
    3: (8.77, 9.45, 37.11, 6.13, 11.73, 39.977548),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (4.43141, 2.11208e-06, 4.04346e-10, -1.01973e-12, 9.65526e-16, -2.57329e-19),
    9: (-2.70928, 7.09063e-07, 3.32149e-09, -4.15992e-11, 1.59397e-13, -2.27454e-16),
    10: (-1.00005, 2.18074e-07, 2.07516e-09, -3.06266e-11, 1.23962e-13, -1.87509e-16),
}  # fmt: skip


def rows(d5, d8, d10, d17, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (87.61, 2.0, 1.618),  # 1
        (25.663, 29.11, None),
        (-64.303, 1.5, 1.688931),
        (38.21, 8.2, 1.761821),
        (7032.775, d5, None),  # 5
        (71.196, 1.5, 1.8),
        (40.515, 9.25, 1.51633),
        (-92.106, d8, None),
        (52.192, 8.27, 1.43875),
        (-62.342, d10, None),  # 10
        (INF, 2.25, None),
        (-44.095, 1.0, 1.6779),
        (25.191, 3.21, 1.805181),
        (172.645, 1.2, None),
        (-95.195, 1.0, 1.563839),  # 15
        (71.541, 2.64, None),
        (INF, d17, None),
        (87.917, 6.68, 1.496999),
        (-22.325, 1.0, 1.567322),
        (-48.853, d20, None),  # 20
        (137.912, 3.68, 1.696797),
        (-66.88, 0.47, None),
        (37.293, 5.44, 1.496999),
        (-81.948, 1.42, 1.772499),
        (31.067, 4.0, None),  # 25
        (37.971, 7.07, 1.43875),
        (-31.802, 1.0, 1.698947),
        (-126.994, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9904044B2/embodiment-2")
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
