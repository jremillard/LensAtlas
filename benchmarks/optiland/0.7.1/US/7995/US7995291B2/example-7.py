"""Document scanner lens, 6 elements, 26.9 mm, f/4.5, 0.111 times. Optiland 0.7.1.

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
DISTANCE = 269.03  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-0.4426, -3.826e-05, -1.315e-06, -1.034e-06, 2.96e-07, -8.591e-08, -1.481e-08, -6.827e-09, 8.089e-10),
    2: (-0.2369, -1.699e-05, 0.0001166, 8.32e-06, 1.858e-06, -5.07e-08, -7.168e-08, -1.452e-08, 3.061e-09),
    9: (-2.0, 0.0001621, 6.916e-05, 4.165e-05, -3.941e-06, -4.525e-08, 7.164e-08, 2.72e-08, -3.853e-09),
    10: (-0.5068, 0.0001636, -4.546e-05, 2.681e-05, -7.745e-07, -6.014e-07, 5.121e-08, 2.321e-08, -1.877e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.78, 2.0, 1.58364),  # 1
    (8.84, 0.91, None),
    (13.18, 4.02, 1.713),
    (-20.71, 0.79, 1.62004),
    (11.83, 1.6, None),  # 5
    (INF, 0.46, None),
    (65.66, 5.42, 1.83481),
    (-16.74, 0.76, None),
    (-27.78, 3.18, 1.53112),
    (-11.71, 3.79, None),  # 10
    (-8.89, 1.06, 1.62588),
    (-49.87, 15.83628, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995291B2/example-7")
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
