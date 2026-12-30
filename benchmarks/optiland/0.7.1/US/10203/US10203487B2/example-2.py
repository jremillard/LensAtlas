"""Wide-angle lens, 9 elements, 1.737 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.087  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    9: (-13.1674, -0.0010182, 0.0013932),
    10: (-2.8701, 0.004699, 0.00094454),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.533, 1.0, 1.816),  # 1
    (8.672, 2.836, None),
    (15.146, 0.9, 1.816),
    (6.344, 2.625, None),
    (26.438, 0.8, 1.8061),  # 5
    (6.169, 4.151, None),
    (30.091, 2.2, 1.92286),
    (-12.306, 3.516, None),
    (-5.943, 0.995, 1.58913),
    (-4.013, 0.1, None),  # 10
    (INF, 0.677, None),
    (-4.275, 0.7, 1.80809),
    (8.879, 3.2, 1.59522),
    (-4.323, 0.2, None),
    (94.574, 2.0, 1.618),  # 15
    (-9.738, 0.1, None),
    (18.254, 2.0, 1.59522),
    (-16.277, 1.0, None),
    (INF, 1.8, 1.51633),
    (INF, 3.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10203487B2/example-2")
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
