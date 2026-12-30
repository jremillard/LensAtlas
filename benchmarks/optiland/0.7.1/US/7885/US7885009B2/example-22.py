"""Projection lens, 8 elements, 6 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.0, 0.019588, -0.0049827, 0.00024413, 5.9265e-05, -1.0185e-06, -1.1003e-06, -7.2421e-08, 8.3668e-09, 2.6983e-09, 2.2473e-10, -7.4684e-12, -1.9011e-11, 1.7363e-12),
    2: (-1.0, 0.019191, -0.0051422, 0.00088385, -0.00011695, -8.8397e-06, 4.643e-06, 5.9892e-07, -9.0173e-08, -4.1461e-08, -3.4133e-09, 1.0835e-09, 4.4459e-10, -6.5512e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.278, 0.8, 1.491),  # 1
    (-16.868, 5.938, None),
    (-108.889, 2.0, 1.8467),
    (-11.021, 0.25, None),
    (-5.87, 0.8, 1.834),  # 5
    (6.476, 0.2, None),
    (9.587, 1.8, 1.575),
    (-19.534, 0.242, None),
    (431.562, 5.0, 1.834),
    (-7.366, 5.1, None),  # 10
    (22612.635, 0.8, 1.8467),
    (8.989, 3.0, 1.497),
    (-14.934, 0.1, None),
    (12.515, 2.3, 1.4875),
    (-33.06, 2.5, None),  # 15
    (INF, 11.5, 1.9037),
    (INF, 2.1, 1.5163),
    (INF, 0.199, None),
    (INF, 0.001286833, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-22")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
