"""Projection lens, 19 elements, 8.75 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 1.0672e-05, -1.4531e-08, -1.6255e-11, 2.654e-14, -1.6977e-17, 0.0, 0.0),
    3: (0.0, 4.0941e-05, -8.7913e-08, 1.1724e-10, -2.2828e-13, 1.8589e-16, 0.0, 0.0),
    4: (-0.69922, -5.3674e-05, 2.8073e-07, -1.88e-09, 4.1721e-12, -7.1972e-15, 0.0, 0.0),
    19: (0.0, 4.2257e-05, 2.2724e-08, -1.1234e-09, -4.9883e-12, 9.3183e-14, -3.9797e-16, 5.8023e-19),
    20: (0.0, 7.279e-05, -3.6838e-07, 1.3362e-09, -1.2455e-11, 8.9472e-14, -3.0403e-16, 3.9255e-19),
    33: (0.0, 1.3948e-05, 1.0937e-08, -1.3559e-10, 1.1651e-12, -5.7383e-15, 9.9706e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (61.901, 4.0, 1.8118),  # 1
    (27.254, 4.64, None),
    (31.258, 3.2, 1.5852),
    (10.158, 30.7, None),
    (610.053, 5.0, 1.8542),  # 5
    (23.547, 4.7, 1.5971),
    (-16.537, 1.06, None),
    (-13.418, 1.2, 1.8542),
    (110.863, 5.8, 1.5971),
    (-19.228, 0.96, None),  # 10
    (131.346, 9.7, 1.4397),
    (-26.221, 27.59, None),
    (94.117, 6.3, 1.8155),
    (-147.45, 0.5, None),
    (29.437, 7.8, 1.8118),  # 15
    (51.717, 23.98, None),
    (-45.558, 1.5, 1.7249),
    (42.334, 6.74, None),
    (500.0, 3.0, 1.6936),
    (66.463, 12.6, None),  # 20
    (-125.583, 8.5, 1.8542),
    (-30.36, 4.15, None),
    (47.555, 6.1, 1.8558),
    (-2769.749, 23.26, None),
    (INF, 7.19, None),  # 25
    (-37.669, 2.5, 1.8558),
    (46.02, 4.0, 1.5971),
    (-39.203, 3.44, None),
    (-36.974, 1.5, 1.7428),
    (21.682, 6.8, 1.5971),  # 30
    (-30.892, 0.5, None),
    (-76000.0, 2.5, 1.5181),
    (-98.967, 7.79, None),
    (-1088.623, 8.8, 1.7758),
    (-29.67, 2.5, None),  # 35
    (INF, 32.0, 1.5181),
    (INF, 2.0, None),
    (INF, 18.0, 1.8119),
    (INF, 5.5, None),  # 39
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9784951B2/example-2")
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
