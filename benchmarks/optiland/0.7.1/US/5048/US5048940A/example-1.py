"""Projection television lens with liquid cooling, 136.04 mm F/1.2, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.543  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -7.3581e-07, -3.665e-11, 8.494e-16, -1.6146e-18),
    11: (0.0, -6.23466e-07, 2.01301e-11, 6.3016e-14, -1.17301e-17),
    12: (0.593475, -7.1072e-07, 2.96041e-10, 1.39995e-13, -4.62997e-17),
    13: (4.8243, 2.5996e-07, 5.7465e-11, 1.06246e-13, -1.60195e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (247.948, 14.5, 1.71641),  # 1
    (-546.392, 1.0, None),
    (89.614, 15.0, 1.69686),
    (208.355, 10.5, None),
    (-1240.869, 4.0, 1.7049),  # 5
    (80.252, 56.0, None),
    (106.064, 26.0, 1.59161),
    (-106.005, 3.5, 1.62443),
    (-227.343, 36.5, None),
    (570.401, 7.5, 1.49425),  # 10
    (-234.462, 23.73, None),
    (-107.275, 5.0, 1.49425),
    (-171.011, 7.84, None),
    (-218.627, 3.2, 1.62443),
    (INF, 15.8, 1.41),  # 15
    (INF, 12.47, 1.5423),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5048940A/example-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
