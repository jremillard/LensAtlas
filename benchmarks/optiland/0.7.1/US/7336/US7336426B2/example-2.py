"""Zoom lens, 11 elements, 5.63 to 56.31 mm, f/3.38 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d10, d19, d21, d23, d25
    1: (0.7, 20.269, 1.455, 7.701, 1.51, 1.181839),
    2: (11.058, 5.804, 8.054, 3.587, 5.625, 1.182054),
    3: (22.026, 0.743, 15.87, 5.454, 3.758, 1.16182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.00090966309, 6.0666976e-05, 1.2490337e-06, -1.5045257e-07),
    19: (0.0, 0.0020248919, 8.8912861e-05, 4.1265896e-06, -1.3462864e-07),
    20: (0.0, -0.0022018853, 7.5736074e-05, 5.2627791e-06, -1.8486094e-07),
    21: (0.0, -0.0027606143, 0.00011129109, 1.9398945e-06, -2.3516025e-08),
    22: (0.0, -0.00042207435, -6.748385e-08, -1.0061393e-06, -5.0608301e-08),
    23: (0.0, -0.00037432804, 3.4635313e-05, -4.725415e-06, 6.3429667e-08),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (25.861, 0.9, 1.84666),  # 1
        (17.284, 0.31, None),
        (17.791, 3.27, 1.72916),
        (364.055, d4, None),
        (33.052, 0.7, 1.883),  # 5
        (5.948, 3.42, None),
        (-17.231, 0.7, 1.72916),
        (24.166, 0.1, None),
        (13.556, 1.57, 1.92286),
        (90.24, d10, None),  # 10
        (INF, 0.8, None),
        (163.463, 1.21, 1.7725),
        (-27.139, 0.1, None),
        (5.753, 2.31, 1.497),
        (-18.502, 1.07, None),  # 15
        (-12.169, 0.7, 1.8061),
        (18.601, 0.79, None),
        (15.475, 1.18, 1.53048),
        (415.54, d19, None),
        (14.452, 0.7, 1.6028),  # 20
        (7.049, d21, None),
        (8.03, 2.04, 1.53048),
        (43.972, d23, None),
        (INF, 1.5, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7336426B2/example-2")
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
