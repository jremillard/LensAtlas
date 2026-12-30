"""Wide-angle lens, 5 elements, 3.37 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.003257, -0.0001093),
    2: (0.0, 0.00364, 0.0003788),
    3: (0.0, 0.03108, -0.002436),
    4: (0.0, -0.001158, -0.004964),
    5: (0.0, 0.02471, 0.0001187),
    6: (0.0, 0.03732, -0.004911),
    8: (0.0, -0.02744, 0.01062),
    9: (0.0, -0.09543, 0.05957),
    10: (0.0, -0.01093, 0.01315),
    11: (0.0, 0.06936, -0.0213),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.888, 0.648, 1.535),  # 1
    (-1042.209, 1.877, None),
    (15.994, 0.6, 1.535),
    (1.995, 1.682, None),
    (-5.093, 0.69, 1.535),  # 5
    (-2.844, 1.544, None),
    (INF, 0.544, None),
    (2.2, 1.434, 1.535),
    (-1.585, 0.1, None),
    (-1.454, 0.346, 1.614),  # 10
    (-2.775, 0.7, None),
    (INF, 0.7, 1.517),
    (INF, 0.556, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291801B2/table-2")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
