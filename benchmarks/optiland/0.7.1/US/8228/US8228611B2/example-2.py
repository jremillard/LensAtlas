"""Projection lens, 5 elements, 8.888 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.0029189, 0.00023684, -2.7969e-06, -2.4992e-07, 5.6704e-09),
    2: (0.0, -0.0037671, 0.0003146, 4.6075e-06, -1.1296e-06, 7.9349e-08),
    3: (0.0, -0.0010876, 0.00012826, -1.2169e-06, 2.9461e-07, -2.0421e-08),
    4: (0.0, 0.0031777, -5.5366e-05, 1.8156e-05, -1.4191e-06, 8.4107e-08),
    8: (0.0, 0.00085359, -0.00028994, 3.7125e-05, -3.5106e-06, 1.3944e-07),
    9: (0.0, -0.0048296, 3.5864e-06, 6.5949e-06, -3.715e-06, 4.469e-08),
    10: (0.0, -0.00017855, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.296193, 0.7, 1.53116),  # 1
    (5.649228, 2.588363, None),
    (-4.46544, 3.489375, 1.53116),
    (-3.8525, 0.1, None),
    (INF, 0.1, None),  # 5
    (5.951511, 2.258944, 1.772454),
    (-28.4526, 0.1, None),
    (28.37077, 0.989484, 1.631919),
    (3.223802, 6.997602, None),
    (7.756468, 2.910413, 1.53116),  # 10
    (-240.875, 0.430301, None),
    (INF, 0.4, 1.508469),
    (INF, 0.306, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8228611B2/example-2")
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
