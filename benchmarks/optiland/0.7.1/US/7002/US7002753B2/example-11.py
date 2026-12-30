"""Projection lens for a rear projection monitor, 203.9 mm F/6, example 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 765.653  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.5264e-07, -2.3729e-12, 4.7708e-15, 4.8536e-19, -2.7977e-23, 1.4041e-26),
    2: (-0.039547, -7.7682e-09, -1.1227e-10, 7.639e-15, -3.5466e-18, -1.305e-21, -1.3674e-26),
    3: (0.0, -3.6287e-09, 1.5885e-11, 1.1955e-14, 2.4914e-18, -4.5688e-22, -2.0648e-25),
    4: (0.0, 6.952e-07, 1.4225e-10, 2.6589e-14, 2.0029e-17, -2.6371e-21, 3.4632e-24),
    12: (0.0, -1.5322e-06, -2.3377e-10, -1.1764e-14, 2.2657e-18, 4.5863e-21, -1.4587e-24),
    13: (-0.72657, -1.0456e-06, -6.3778e-11, 5.7635e-15, 1.2749e-17, 1.443e-21, -5.474e-25),
    15: (-1.0, 8.6128e-09, -1.1176e-12, 5.142e-17, -7.0786e-22, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (161.723, 6.5, 1.49378),  # 1
    (69.4456, 29.54708, None),
    (-222.9943, 6.5, 1.59495),
    (-658.8382, 26.04984, None),
    (INF, 30.0, None),  # 5
    (INF, 1.22147, None),
    (144.0267, 10.0, 1.72056),
    (-124.6048, 29.68391, None),
    (-198.3449, 4.0, 1.81264),
    (159.6097, 14.0, 1.51872),  # 10
    (-193.4253, 41.53725, None),
    (-108.6317, 7.0, 1.49378),
    (-121.6245, 184.5155, None),
    (INF, 2.0, 1.49378),
    (-125.0, 15.0, None),  # 15
    (INF, 1.8, 1.51872),
    (INF, 0.01327, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7002753B2/example-11")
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
out["element_3"] = 1 / focal_length(build(ROWS[6:8], first=7))
out["element_4"] = 1 / focal_length(build(ROWS[8:10], first=9))
out["element_5"] = 1 / focal_length(build(ROWS[9:11], front=1.81264, first=10))
out["element_6"] = 1 / focal_length(build(ROWS[11:13], first=12))
out["element_7"] = 1 / focal_length(build(ROWS[13:15], first=14))
print(json.dumps(out))
