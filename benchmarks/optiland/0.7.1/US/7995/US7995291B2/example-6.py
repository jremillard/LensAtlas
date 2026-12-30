"""Document scanner lens, 6 elements, 27 mm, f/4.5, 0.111 times. Optiland 0.7.1.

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
DISTANCE = 266.66  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (0.0, 2.329e-05, 1.29e-05, -3.263e-06, 1.538e-07, -5.566e-08, -1.877e-08, -1.22e-09, 7.879e-11),
    10: (-0.95481, 0.000455, 6.982e-05, -1.775e-06, 9.245e-08, -8.982e-08, -1.717e-08, -1.32e-09, 1.627e-10),
    11: (-0.97521, 0.0008766, 6.974e-06, 1.096e-05, -1.635e-06, -1.126e-07, 8.231e-09, 1.662e-09, -4.373e-11),
    12: (-2.0, 0.000305, -5.642e-06, -4.8e-06, 3.268e-07, 1.813e-08, 6.886e-10, 1.157e-10, -2.39e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.62, 1.0, 1.58144),  # 1
    (7.74, 0.87, None),
    (9.69, 4.45, 1.83481),
    (-86.44, 0.82, 1.74077),
    (12.99, 1.91, None),  # 5
    (INF, 4.24, None),
    (-480.05, 3.22, 1.834),
    (-21.41, 0.34, None),
    (-344.63, 4.77, 1.53112),
    (-10.39, 2.28, None),  # 10
    (-11.0, 2.1, 1.58364),
    (61.39, 15.88816, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995291B2/example-6")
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
