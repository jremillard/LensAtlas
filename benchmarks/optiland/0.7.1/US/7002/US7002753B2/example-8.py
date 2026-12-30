"""Projection lens for a rear projection monitor, 84.64 mm F/4.56, example 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 706.58  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.3663e-06, -7.2971e-10, 3.4739e-13, 6.4405e-18, -1.0543e-19, 3.8994e-23),
    2: (-0.039547, 6.2351e-08, -1.7631e-09, 2.0457e-12, -2.7025e-15, -2.544e-19, 3.0154e-22),
    3: (0.0, -1.7792e-08, -2.8884e-10, -3.9648e-13, 3.0951e-16, 7.2473e-19, -3.6214e-22),
    4: (0.0, 2.0068e-06, -2.8238e-10, -4.4828e-13, 5.6264e-15, -7.0143e-18, 3.8836e-21),
    11: (0.0, -3.9433e-06, -4.3889e-09, 4.3142e-12, 6.7264e-15, 9.2526e-18, 7.5354e-21),
    12: (-0.72657, -2.8029e-06, -9.1027e-10, -4.34e-12, 3.2915e-15, 1.1406e-17, 1.2606e-20),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (105.2922, 5.5, 1.49378),  # 1
    (37.5621, 26.71513, None),
    (-91.1548, 4.5, 1.59495),
    (815.625, 25.11702, None),
    (71.1566, 10.0, 1.75453),  # 5
    (-141.9667, 9.1951, None),
    (INF, 13.33371, None),
    (5825.678, 12.0, 1.52033),
    (-35.4927, 2.5, 1.81264),
    (-343.9931, 4.99551, None),  # 10
    (-57.7633, 8.0, 1.49378),
    (-31.8511, 120.0577, None),
    (INF, 3.0, 1.49378),
    (-100.0, 5.00407, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-8")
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
out["element_3"] = 1 / focal_length(build(ROWS[4:6], first=5))
out["element_4"] = 1 / focal_length(build(ROWS[7:9], first=8))
out["element_5"] = 1 / focal_length(build(ROWS[8:10], front=1.52033, first=9))
out["element_6"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_7"] = 1 / focal_length(build(ROWS[12:14], first=13))
print(json.dumps(out))
