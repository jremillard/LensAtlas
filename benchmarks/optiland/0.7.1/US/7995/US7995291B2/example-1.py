"""Document scanner lens, 6 elements, 31.4 mm, f/4.5, 0.22 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 173.76  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (-0.0031, 8.346e-06, 9.859e-06, 2.831e-05, -8.065e-06, -6.517e-07, 4.165e-07, 1.014e-07, -2.96e-08),
    8: (0.0, -9.93e-05, 0.0001711, -2.352e-05, 6.034e-07, 4.713e-07, 2.772e-08, -9.005e-09, -3.832e-10),
    11: (0.0, -0.0009658, -2.778e-05, 3.558e-06, -3.003e-07, 1.003e-09, 1.526e-09, 1.509e-10, -1.137e-11),
    12: (0.0, -0.0009484, 1.027e-06, 9.595e-07, 9.006e-08, 4.936e-10, -1.723e-10, -9.511e-12, 4.33e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.98, 1.34, 1.59551),  # 1
    (10.16, 1.73, None),
    (14.17, 4.9, 1.83481),
    (369.49, 0.99, 1.84666),
    (22.54, 3.09, None),  # 5
    (INF, 0.01, None),
    (22.47, 2.27, 1.53112),
    (48.26, 0.64, None),
    (-91.65, 10.9, 1.755),
    (-16.3, 11.58, None),  # 10
    (-14.05, 2.46, 1.58364),
    (-85.64, 15.88177, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995291B2/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
