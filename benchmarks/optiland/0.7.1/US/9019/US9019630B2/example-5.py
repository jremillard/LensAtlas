"""Miniature camera lens, 3 elements, 2.82 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.6368, 0.037375, -0.19509, -1.5605, 3.6067, -4.7412, 0.0),
    2: (0.19636, -0.31481, -0.44794, 2.2946, -6.8502, 7.7828, 0.0),
    4: (-1.4805, -0.14855, 0.99527, 8.7122, -29.305, 26.425, 0.0),
    5: (-2.5717, -0.15227, 1.1881, 2.1143, -4.9754, 2.0035, 0.0),
    6: (-0.60079, -0.33094, 0.15975, -0.046899, 0.0060024, -0.017764, 0.0092404),
    7: (-5.7951, -0.15807, 0.061468, -0.030917, 0.013806, -0.0056149, 0.0010127),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.653, 0.528, 1.544),  # 1
    (-3.117, -0.068, None),
    (INF, 0.489, None),
    (-0.687, 0.24, 1.634),
    (-0.941, 0.616, None),  # 5
    (1.914, 0.584, 1.65),
    (1.472, 0.3, None),
    (INF, 0.3, 1.517),
    (INF, 0.412, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9019630B2/example-5")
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
