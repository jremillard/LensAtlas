"""Projection lens, 6 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.1487622, 0.1061826, -0.7772136, 1.423734, -0.01743163, -2.2373, 2.239019, -0.7420469, 0.01481514, 0.008135563, 0.003854889, 0.001673169),
    2: (-1.0, -0.1423979, 0.03566732, -0.07013887, -0.3815753, 1.334069, 1.091733, -4.788826, 3.174417, -0.1309581, -0.06905135, -0.03319774, -0.01502757),
    10: (0.0, 0.0, 0.005367273, -0.0001559597, -0.00350536, -0.002353013, 9.284561e-05, 0.0007031417, 0.0003455935, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.01018729, 0.00204833, 0.004043884, 0.003421017, 0.0007978354, -0.0002600831, -0.0002663107, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -0.05210003, 0.03392131, -0.04385224, -0.004416626, -0.02005016, -0.0001524929, -0.02622061, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.0, -0.01479955, 0.06295582, -0.05665995, -0.005949194, -0.03381479, -0.002243328, 0.000465515, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.799, 0.16, 1.491),  # 1
    (0.624, 1.65, None),
    (INF, 0.1, None),
    (2.129, 0.29, 1.6762),
    (-5.432, 1.48, None),  # 5
    (-1.025, 0.06, 1.7847),
    (3.441, 0.02, None),
    (4.721, 0.38, 1.4875),
    (-1.321, 0.01, None),
    (2.702, 0.67, 1.5365),  # 10
    (-1.575, 0.01, None),
    (2.338, 0.27, 1.491),
    (18.886, 0.67, None),
    (INF, 1.63, 1.5163),
    (INF, -0.005171954, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345354B2/example-3")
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
