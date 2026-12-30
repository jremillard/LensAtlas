"""Projection lens, 7 elements, 1 mm, f/1.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (0.0, -0.045553, 0.32388, -0.36621, 0.21686, -0.033163, -0.05856, -0.042026, 0.03046, 0.13276, 0.16897, 0.034396, -0.37377),
    4: (0.0, -0.056558, 0.2384, -0.2898, -0.1389, 0.16183, -0.038183, -0.10659, -0.041166, 0.096265, 0.28088, 0.25612, -1.083),
    14: (0.0, 0.0, -0.039005, -0.0539, 0.0014388, -0.043694, -0.041959, 0.012586, -0.01658, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, -0.016441, -0.0037355, -0.10696, 0.029177, -0.028975, 0.0025934, -0.002122, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.075, 0.09, 1.5163),  # 1
    (0.94, 0.34, None),
    (2.915, 0.13, 1.491),
    (1.049, 1.13, None),
    (INF, 0.21, None),  # 5
    (1.744, 0.29, 1.7234),
    (-8.405, 1.21, None),
    (-1.01, 0.06, 1.8052),
    (3.053, 0.02, None),
    (4.843, 0.43, 1.6031),  # 10
    (-1.212, 0.19, None),
    (2.456, 0.55, 1.4875),
    (-1.924, 0.01, None),
    (1.801, 0.27, 1.491),
    (4.989, 0.55, None),  # 15
    (INF, 1.54, 1.5163),
    (INF, -0.008502425, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462438B2/example-4")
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
