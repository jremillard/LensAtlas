"""Telephoto lens, 3 elements, 28 mm, f/3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (99.0, 0.0016821, 0.0012718, -0.0002612, 1.7968e-05, 9.4854e-07, -2.6798e-07, 2.0368e-08, -7.1358e-10, 9.816e-12),
    2: (85.5331, 0.0012142, 0.002036, -0.00045553, 4.4506e-05, -1.0599e-06, -1.9979e-07, 2.102e-08, -8.3037e-10, 1.2253e-11),
    4: (-3.63, 0.00058476, 0.00067696, -0.00020474, 3.2655e-05, -3.2122e-06, 1.9907e-07, -7.5449e-09, 1.5929e-10, -1.4331e-12),
    5: (-1.0519, -0.0028827, 0.00045462, -0.00011102, 1.9721e-05, -2.2707e-06, 1.6422e-07, -7.0722e-09, 1.6144e-10, -1.4389e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-400.0, 0.3036, 1.546),  # 1
    (-67.9552, 0.6059, None),
    (INF, 0.025, None),
    (4.9107, 1.6697, 1.666),
    (3.339, 1.3206, None),  # 5
    (13.8217, 1.0753, 1.642),
    (-24.7424, 5.6327, None),
    (INF, 0.21, 1.517),
    (INF, 18.928588, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11579407B2/table-7")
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
