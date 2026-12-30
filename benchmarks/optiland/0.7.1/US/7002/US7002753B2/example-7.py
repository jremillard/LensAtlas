"""Projection lens for a rear projection monitor, 85.72 mm F/4.62, example 7. Optiland 0.7.1.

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
DISTANCE = 706.58  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.2764e-06, -7.7021e-10, 3.8376e-13, 1.6319e-17, -1.0731e-19, 3.7101e-23),
    2: (-0.039547, -1.2308e-07, -1.7255e-09, 1.902e-12, -2.6868e-15, -1.7251e-19, 3.6916e-22),
    3: (0.0, 2.262e-07, -2.3695e-10, -3.6687e-13, 3.0616e-16, 7.3661e-19, -3.6454e-22),
    4: (0.0, 2.6449e-06, -1.6486e-10, 3.1694e-14, 5.7633e-15, -6.8953e-18, 3.9386e-21),
    11: (0.0, -3.0996e-06, -4.5377e-09, 2.5145e-12, 1.9829e-15, -3.7589e-18, 1.1609e-20),
    12: (-0.72657, -3.2036e-06, -2.6466e-10, -3.6602e-12, 3.2396e-15, 6.1979e-18, -2.5395e-21),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (108.7661, 5.5, 1.49378),  # 1
    (37.2931, 26.02508, None),
    (-140.0141, 4.5, 1.59495),
    (6965.584, 40.11823, None),
    (INF, -4.78181, None),  # 5
    (64.6155, 8.0, 1.75453),
    (-135.0031, 18.00242, None),
    (-224.2957, 2.5, 1.81264),
    (44.2473, 15.0, 1.48915),
    (-59.2993, 6.0, None),  # 10
    (-33.7804, 6.0, 1.49378),
    (-34.8787, 114.9214, None),
    (INF, 3.0, 1.49378),
    (-100.0, 5.05582, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-7")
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
