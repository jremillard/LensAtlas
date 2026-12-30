"""Compact projection lens, 7.2 mm, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.36  # no value depends on it
DISTANCE = 650.0  # of the object

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.0, -2.0522e-05, 0.0, -0.0021713, 0.0010645, 0.00012716, -0.0002024, 2.7888e-05, 0.0, 0.0),
    2: (0.0, -0.0050189, 0.0, 0.0023076, -0.0019805, -0.00010892, 0.00045598, -0.00010471, 0.0, 0.0),
    8: (0.0, -0.00055378, 0.00013756, -7.2296e-05, 1.0758e-05, 1.1263e-06, -3.4737e-07, -4.5875e-08, 1.2692e-08, -4.1538e-10),
    9: (0.0, 0.00067181, -1.2216e-05, -8.6767e-06, -4.0784e-06, 7.7699e-07, 1.5478e-07, -2.5932e-08, -9.1712e-09, 1.5781e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.62, 1.97, 1.6336),  # 1
    (-10.72, 1.32, None),
    (INF, 0.8, None),
    (-2.5, 0.6, 1.8467),
    (INF, 0.1, None),  # 5
    (-32.99, 3.72, 1.7292),
    (-4.43, 0.1, None),
    (7.18, 4.12, 1.5101),
    (-13.44, 2.37, None),
    (INF, 6.1, 1.6385),  # 10
    (INF, 0.4, 1.4875),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8947792B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
