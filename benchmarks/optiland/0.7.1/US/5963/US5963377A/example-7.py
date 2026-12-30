"""Zoom lens, 18 elements, 6.1 to 14.6 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.31  # no value depends on it

POSITIONS = {  # d10, d19, d25, d32, d36
    1: (7.987, 0.801, 1.929, 0.1, 0.500042),
    2: (1.982, 2.215, 0.708, 2.441, 0.499225),
    3: (0.102, 3.184, 0.1, 4.34, 0.499495),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -0.00018478, -2.5479e-06, -3.0428e-07, 1.7274e-08, -6.7789e-10),
    25: (0.0, -0.00011317, 7.9756e-06, 3.3989e-06, -4.3611e-07, 3.417e-08),
    29: (0.0, 0.00017682, -9.4586e-06, -6.5417e-07, 2.2065e-08, 1.3614e-09),
    36: (0.0, 0.0096016, -0.001034, 7.6919e-06, 1.0775e-06, 3.6429e-08),
}  # fmt: skip


def rows(d10, d19, d25, d32, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (-66.552, 0.787, 1.58913),  # 1
        (139.748, 0.1, None),
        (10.614, 0.3, 1.713),
        (7.465, 1.782, None),
        (-33.623, 0.919, 1.70154),  # 5
        (-14.039, 0.113, None),
        (-11.031, 0.5, 1.7725),
        (9.179, 0.21, None),
        (10.361, 0.7, 1.84666),
        (48.117, d10, None),  # 10
        (INF, 0.1, None),
        (18.496, 0.5, 1.84666),
        (8.406, 1.222, 1.67),
        (-20.334, 0.1, None),
        (10.373, 0.5, 1.84666),  # 15
        (6.672, 1.041, 1.6968),
        (42.664, 0.1, None),
        (8.498, 0.741, 1.691),
        (20.536, d19, None),
        (INF, 0.7, None),  # 20
        (65.843, 0.76, 1.7552),
        (-6.562, 0.629, 1.60311),
        (6.958, 0.68, None),
        (-7.402, 0.3, 1.618),
        (-142.093, d25, None),  # 25
        (45.557, 0.3, 1.84666),
        (7.16, 0.131, None),
        (7.848, 1.868, 1.7725),
        (-9.057, 0.1, None),
        (6.729, 1.7, 1.51742),  # 30
        (-6.506, 0.3, 1.834),
        (40.916, d32, None),
        (INF, 4.0, 1.5168),
        (INF, 0.5, None),
        (INF, 2.0, 1.5168),  # 35
        (-23.0, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5963377A/example-7")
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
