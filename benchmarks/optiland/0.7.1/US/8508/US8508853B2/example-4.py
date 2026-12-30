"""Projection lens, 5 elements, 1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-4.14851, -0.0661968, 2.8187, -4.66732, 0.298682, 1.6542, 3.63951, 1.33482, -0.0982329, -13.0654, -12.5728, 6.09613, -0.0342693, 128.975, -128.972),
    2: (-1.30846, -0.00237276, 2.68695, -0.966343, -8.6782, 7.44644, 9.67244, 8.41488, -4.35324, -37.446, -110.756, 119.027, 476.426, -1643.98, 1792.35),
    6: (0.0, 0.0, -0.0679485, 0.0173525, -0.0676742, 0.75316, -3.71098, 6.36458, -3.91416, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 0.0422498, 0.105454, 0.166447, -1.13876, 0.810652, 1.21274, -1.5005, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.658, 0.21, 1.491),  # 1
    (1.026, 1.28, None),
    (-40.487, 0.178, 1.713),
    (-1.561, 0.06, None),
    (INF, 1.557, None),  # 5
    (5.154, 0.404, 1.491),
    (-1.463, 0.011, None),
    (-9.178, 0.071, 1.8052),
    (1.652, 0.438, 1.5891),
    (-2.121, 0.72, None),  # 10
    (INF, 1.367, 1.5163),
    (INF, 0.001375154, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8508853B2/example-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
