"""Miniature camera lens, 3 elements, 3.13 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.21909, -0.0095164, -0.1433, 0.31678, -0.62634, 0.0, 0.0),
    2: (50.0, -0.12096, 0.059601, -0.76228, 0.73072, 0.0, 0.0),
    4: (0.13265, -0.049637, 0.13914, 0.7035, -2.0442, 2.0196, -0.53313),
    5: (-6.4148, -0.21854, 0.51289, -0.30467, 0.12823, 0.24972, -0.20392),
    6: (-5.7788, -0.20436, 0.13463, -0.059634, 0.013326, 0.0014838, -0.00079376),
    7: (-4.5007, -0.14367, 0.058812, -0.015766, -0.0025177, 0.001843, -0.00018629),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.319, 0.532, 1.544),  # 1
    (40.0, 0.0, None),
    (INF, 0.459, None),
    (-1.249, 0.574, 1.64),
    (-1.835, 0.487, None),  # 5
    (1.388, 0.491, 1.535),
    (1.182, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 0.427, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8537474B1/example-3")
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
