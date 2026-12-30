"""Projection lens for a rear projection monitor, 88.79 mm F/4, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 466.092  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.6902e-06, -1.1881e-09, 4.7889e-13, 6.092e-17, -1.3247e-19, 3.841e-23),
    2: (-0.039547, 7.9129e-07, -3.4931e-09, 2.8095e-12, -3.3595e-15, -4.5331e-19, 4.2323e-22),
    3: (0.0, -8.5962e-08, -9.0279e-11, -3.5294e-13, 2.2646e-16, 6.015e-19, -3.0941e-22),
    4: (0.0, 2.8974e-06, 4.3473e-10, 5.6391e-13, 6.3838e-15, -1.1068e-17, 8.7227e-21),
    11: (0.0, -4.6342e-06, -7.6732e-09, 3.304e-12, 4.4011e-15, -3.7987e-18, 1.6378e-20),
    12: (-0.72657, -4.2455e-06, -2.125e-09, -6.438e-12, 3.9202e-15, 1.1611e-17, 7.5125e-22),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (92.8652, 4.93053, 1.49378),  # 1
    (36.8568, 22.21431, None),
    (-137.4044, 3.94442, 1.59495),
    (36825.73, 28.02358, None),
    (INF, 1.0, None),  # 5
    (76.5188, 9.0, 1.83932),
    (-100.4771, 14.9457, None),
    (-118.6745, 2.10369, 1.81264),
    (42.3008, 15.0, 1.57366),
    (-116.9366, 7.56015, None),  # 10
    (-40.1673, 5.58793, 1.49378),
    (-31.3642, 111.317, None),
    (INF, 3.28702, 1.49378),
    (-85.4625, 5.0011, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["element_1"] = 1 / focal_length(build(ROWS[0:2], first=1))
out["element_2"] = 1 / focal_length(build(ROWS[2:4], first=3))
out["element_3"] = 1 / focal_length(build(ROWS[5:7], first=6))
out["element_4"] = 1 / focal_length(build(ROWS[7:9], first=8))
out["element_5"] = 1 / focal_length(build(ROWS[8:10], front=1.81264, first=9))
out["element_6"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_7"] = 1 / focal_length(build(ROWS[12:14], first=13))
print(json.dumps(out))
