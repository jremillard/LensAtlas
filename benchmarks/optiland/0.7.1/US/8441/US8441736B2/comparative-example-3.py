"""Projection lens, 5 elements, 1 mm, f/1.4. Optiland 0.7.1.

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
    1: (0.0, -0.12692, -0.037693, -0.93956, 2.0555, -0.05806, -3.4249, 3.566, -1.2554, 0.031053, 0.018421, 0.0093036, 0.0042929),
    2: (-1.0, -0.13408, -0.085769, 0.011393, -0.60226, 2.0039, 1.8231, -7.6313, 5.3009, -0.32188, -0.19071, -0.10047, -0.049146),
    10: (0.0, 0.0, -0.0544, -0.034578, 0.069349, -0.03612, -0.038393, 0.0011149, 0.017011, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.043135, 0.055315, -0.10194, 0.0097777, 0.038552, 0.0034088, -0.012395, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.753, 0.15, 1.491),  # 1
    (0.659, 1.7, None),
    (INF, 0.9, None),
    (1.539, 0.35, 1.6069),
    (-9.65, 1.09, None),  # 5
    (-0.938, 0.06, 1.8467),
    (4.004, 0.0, None),
    (4.13, 0.47, 1.713),
    (-1.141, 0.01, None),
    (1.425, 0.48, 1.491),  # 10
    (-3.991, 0.46, None),
    (INF, 1.54, 1.5163),
    (INF, -0.003939306, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8441736B2/comparative-example-3")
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
