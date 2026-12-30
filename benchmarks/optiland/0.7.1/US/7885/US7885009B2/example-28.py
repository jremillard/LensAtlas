"""Projection lens, 8 elements, 7.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (-1.0, 0.0029956, -0.00031215, 0.00055367, -0.00030257, 1.0891e-05, 2.4675e-05, 4.3736e-06, -9.9757e-07, -7.3777e-07, -1.4447e-07, 4.0097e-08, 3.0984e-08, -6.0125e-09),
    4: (-1.0, 0.0014203, 0.0027631, -0.0021573, 0.00033427, 0.00019084, 7.9333e-06, -1.8893e-05, -6.6959e-06, 2.6344e-07, 7.6795e-07, 1.2408e-07, -4.8733e-08, -1.2184e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.8, 0.8, 1.74),  # 1
    (3.81, 2.09, None),
    (10.648, 2.0, 1.491),
    (11.293, 1.87, None),
    (-100.578, 5.0, 1.7847),  # 5
    (-8.258, 1.15, None),
    (INF, 4.43, None),
    (-27.693, 0.8, 1.8061),
    (13.37, 2.0, None),
    (29.487, 3.0, 1.7292),  # 10
    (-10.33, 1.35, None),
    (35.206, 0.8, 1.8467),
    (9.006, 3.0, 1.497),
    (-30.335, 0.1, None),
    (16.589, 2.0, 1.4875),  # 15
    (-137.61, 3.12, None),
    (INF, 11.5, 1.9037),
    (INF, 2.1, 1.5163),
    (INF, -0.004357703, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-28")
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
