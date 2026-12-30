"""Document scanner lens, 6 elements, 27.2 mm, f/4.5, 0.111 times. Optiland 0.7.1.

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
DISTANCE = 266.79  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (-1.9931, 1.078e-05, -7.802e-05, -7.721e-06, -9.163e-06, 4.415e-06, 1.358e-06, -1.602e-07, -1.072e-07),
    8: (-0.0001, -0.000178, 6.476e-05, -6.989e-05, 1.777e-06, 2.469e-06, 7.882e-08, -8.793e-08, 1.215e-09),
    11: (-0.4144, -0.0003342, -5.789e-05, 2.968e-05, -6.139e-07, -1.517e-07, -4.322e-09, -7.68e-10, 8.917e-11),
    12: (-2.0, -0.0004122, 4.02e-05, 7.337e-06, 5.592e-07, -5.062e-08, -1.02e-08, -4.548e-10, 1.085e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.96, 1.19, 1.51742),  # 1
    (6.93, 1.17, None),
    (9.41, 4.27, 1.83481),
    (-223.15, 0.81, 1.74077),
    (9.38, 1.97, None),  # 5
    (INF, 0.17, None),
    (23.53, 2.42, 1.53112),
    (292.93, 0.5, None),
    (-48.48, 5.6, 1.755),
    (-11.76, 7.39, None),  # 10
    (-10.13, 1.17, 1.58364),
    (-19.29, 15.90023, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995291B2/example-5")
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
