"""Dot projector lens, 3 lenses, 3.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-34.357, 0.68351, 0.52701, -1.0157, 0.36591, 1.4452),
    2: (-5.1083, 0.29371, 0.25816, -0.05711, -1.5555, 3.495),
    3: (-1.3695, -0.05199, -2.1888, 0.80976, -5.2364, -0.02288),
    4: (-5.6461, 0.22615, -0.72416, 0.78852, -0.01364, 0.014131),
    5: (26.0634, -0.03434, -0.00501, -0.00381, 0.004771, -0.00103),
    6: (-2.1499, -0.07815, 0.008924, -0.00927, 0.001496, -0.00068),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.0467, 0.4065, 1.49),  # 1
    (-1.5944, 0.6656, None),
    (-0.5372, 0.2925, 1.53),
    (-1.5431, 0.7374, None),
    (8.8505, 0.848, 1.53),  # 5
    (-1.422, 0.05, None),
    (INF, 500.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11137573B2/example-2")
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
