"""Miniature camera lens, 4 elements, 4.24 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.396, -0.0010349, -0.033372, 0.029815, -0.11699, 0.016869, 0.0, 0.0),
    2: (-1.0, -0.15629, 0.061381, 0.00014497, -0.082061, 0.034773, 0.0, 0.0),
    4: (-1.0, -0.012051, 0.24071, -0.17614, 0.085465, 0.017518, 0.0, 0.0),
    5: (-10.0, 0.14376, 0.22513, -0.2094, 0.16181, 0.011102, 0.0, 0.0),
    6: (-1.2732, -0.054571, -0.14167, 0.43308, -0.51869, 0.50188, -0.34547, 0.1099),
    7: (-2.4919, -0.13836, 0.032188, 0.029626, 0.022476, -0.0088402, -0.010509, 0.0046847),
    8: (0.0, -0.036118, 0.008926, -0.00027124, -0.0017875, -0.00020505, 0.0002157, 2.5326e-06),
    9: (-14.828, -0.058863, 0.021901, -7.648, 0.0014801, -0.0001425, -7.503e-07, 7.7316e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.477, 0.564, 1.544),  # 1
    (12.628, -0.025, None),
    (INF, 0.101, None),
    (-16.191, 0.23, 1.65),
    (9.639, 0.887, None),  # 5
    (-1.278, 0.503, 1.544),
    (-0.915, 0.05, None),
    (-16.008, 0.996, 1.535),
    (2.174, 0.8, None),
    (INF, 0.3, 1.517),  # 10
    (INF, 0.499, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817389B2/example-4")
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
