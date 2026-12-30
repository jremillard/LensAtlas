"""Small wide-angle projection lens f/2.8, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.076  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.6544, 0.11192, -0.038564, 0.0076475, 4.5286e-05, -0.00045501, 0.00011758, -1.0982e-05),
    2: (-150.6171, 0.30015, -0.21827, 0.26531, -0.16131, -0.003027, 0.049111, -0.015123),
    6: (-60.3983, 0.0044291, 0.0063563, -0.0027209, 0.0011149, -0.0017835, 0.0010267, -0.00011724),
    7: (-2.6443, -0.0044377, 0.00018424, 0.002821, -0.0012475, 0.0011221, -0.0007888, 0.00018278),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.2163, 0.4717, 1.5351),  # 1
    (-3.8848, 0.5552, None),
    (INF, 2.55, 1.5168),
    (INF, 0.1, None),
    (INF, 1.4357, None),  # 5
    (17.8461, 1.1684, 1.5351),
    (-2.6404, 0.0921, None),
    (8.779, 1.8211, 1.6385),
    (-5.3074, 2.9059, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568714B2/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
