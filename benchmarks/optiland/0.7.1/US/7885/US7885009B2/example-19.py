"""Projection lens, 7 elements, 6.4 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00046844, -6.5699e-05, 2.554e-06, -7.7769e-08),
    4: (0.0, -0.00035489, -0.000106, 5.361e-07, -2.9771e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.594, 0.65, 1.7859),  # 1
    (4.352, 1.675, None),
    (29.643, 0.75, 1.8061),
    (5.495, 0.557, None),
    (16.773, 5.077, 1.699),  # 5
    (-10.786, 2.017, None),
    (INF, 2.4, None),
    (INF, 0.691, None),
    (-25.343, 4.984, 1.834),
    (-10.158, 3.962, None),  # 10
    (INF, 0.6, 1.8467),
    (9.181, 3.696, 1.4875),
    (-14.207, 1.602, None),
    (17.841, 2.641, 1.755),
    (-65.1, 1.071, None),  # 15
    (INF, 11.5, 1.9037),
    (INF, 1.5, None),
    (INF, 2.1, 1.5163),
    (INF, -0.0003002059, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-19")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
