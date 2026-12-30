"""Projection lens, 14 elements, focal length 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.01272, 0.001214, -0.0002824, -3.062e-05, 1.095e-05, -6.125e-07, -4.189e-08, 4.655e-09, 2.309e-10, -3.549e-11),
    2: (-3.798, 0.01402, 0.0009241, -0.0003445, 1.07e-06, -1.085e-06, -3.361e-07, 7.771e-08, 6.281e-09, -2.58e-10, -7.51e-11),
    17: (0.0, 0.0, 0.03105, -0.009028, 0.0007487, 0.007167, -0.004956, 0.0005469, 0.0002853, 0.0, 0.0),
    18: (0.0, 0.0, 0.02916, -0.01722, 0.01547, -0.008427, 0.003808, -0.001863, 0.0004399, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-15.582, 1.109, 1.491),  # 1
    (19.821, 2.063, None),
    (7.261, 0.45, 1.773),
    (3.739, 1.351, None),
    (11.797, 0.346, 1.847),  # 5
    (2.772, 2.164, None),
    (-5.088, 0.26, 1.623),
    (4.681, 1.041, 1.603),
    (-6.559, 3.811, None),
    (526.068, 0.336, 1.847),  # 10
    (-12.338, 0.52, None),
    (INF, 2.266, None),
    (3.668, 0.976, 1.699),
    (-3.048, 0.173, 1.804),
    (2.165, 1.188, 1.497),  # 15
    (-6.905, 0.083, None),
    (-4.949, 0.473, 1.51),
    (-5.679, 0.052, None),
    (5.476, 1.104, 1.487),
    (-5.154, 0.173, 1.847),  # 20
    (3.649, 1.321, 1.497),
    (-5.425, 0.052, None),
    (7.613, 1.125, 1.497),
    (-6.384, 1.156, None),
    (INF, 4.018, 1.639),  # 25
    (INF, 0.191, 1.487),
    (INF, 0.006521772, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7663806B2/example-5")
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
