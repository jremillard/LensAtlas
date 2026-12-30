"""Projection lens, 7 elements, 1 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -0.24087, 0.57523, -1.4615, 1.854, 0.056049, -3.2092, 3.6697, -1.2993),
    2: (-1.0, -0.15315, -0.43375, 1.9835, -3.3526, 1.117, 3.4662, -5.7637, 3.4975),
    3: (0.0, 0.0, -2.2059, 0.13574, 1.2002, 1.0753, 0.12712, -0.92291, -1.2333),
    4: (-1.0, 0.0, -2.1855, 0.97954, 1.3798, 1.0836, -0.034419, -1.4543, -0.39121),
    14: (0.0, 0.0, -0.099651, 0.0, -0.15628, 0.0, 0.0094794, 0.0, 0.052511),
    15: (0.0, 0.0, -0.080922, 0.0, -0.20374, 0.0, 0.13115, 0.0, 0.0053633),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.456, 0.15, 1.491),  # 1
    (0.584, 0.39, None),
    (0.843, 0.13, 1.491),
    (0.671, 0.81, None),
    (INF, 0.66, None),  # 5
    (1.92, 0.33, 1.7015),
    (-4.122, 1.12, None),
    (-1.009, 0.06, 1.8052),
    (3.259, 0.04, None),
    (8.342, 0.4, 1.5163),  # 10
    (-1.07, 0.01, None),
    (2.282, 0.56, 1.4875),
    (-1.87, 0.01, None),
    (1.8, 0.25, 1.491),
    (3.67, 0.54, None),  # 15
    (INF, 1.54, 1.5163),
    (INF, -0.001249907, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462438B2/example-2")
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
