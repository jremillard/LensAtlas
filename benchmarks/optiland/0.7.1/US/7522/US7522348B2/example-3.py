"""Zoom projection lens, 11 elements, 0.997 to 1.197 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d17, d19, d23
    1: (0.7, 0.897, 0.177, 0.053, 0.011, -0.009854583),
    2: (0.598, 0.578, 0.601, 0.048, 0.011, -0.0112478),
    3: (0.515, 0.276, 1.002, 0.033, 0.011, -0.01387195),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-6.0000298, -0.0028654115, -0.085466024, -0.021926182, 0.73061984, -1.033307, 0.46909851),
    4: (-1.6568687, 0.01566655, -0.67334943, 1.0117742, -0.44457365, -0.18182238, 0.11158279),
    18: (-5.9956237, 0.0, 0.019317201, 0.017312138, 0.025758225, 0.017343697, -0.024964598),
    19: (2.2751599, 0.0, 0.10541612, -0.047545677, 0.095354593, 0.048945297, -0.057074197),
}  # fmt: skip


def rows(d4, d8, d12, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (12.482, 0.079, 1.62299),  # 1
        (1.058, 0.256, None),
        (1.189, 0.122, 1.53039),
        (0.782, d4, None),
        (4.656, 0.265, 1.8061),  # 5
        (-16.922, 0.011, None),
        (3.245, 0.265, 1.8061),
        (-7.224, d8, None),
        (-6.434, 0.058, 1.78472),
        (12.612, 0.182, None),  # 10
        (4.12, 0.265, 1.713),
        (-4.459, d12, None),
        (2.185, 0.053, 1.62299),
        (1.296, 0.235, None),
        (-0.894, 0.058, 1.69895),  # 15
        (1.961, 0.385, 1.62041),
        (-1.301, d17, None),
        (7.847, 0.224, 1.53039),
        (-3.563, d19, None),
        (3.598, 0.416, 1.62041),  # 20
        (-1.842, 0.715, None),
        (INF, 1.313, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7522348B2/example-3")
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
