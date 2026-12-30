"""Miniature camera lens, 2 elements, 4.3 mm. Optiland 0.7.1.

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
    3: (0.5907, -0.026866, -0.1006, 0.33323, -0.75091, 0.77292, -0.3353, 0.0),
    4: (-93.9573, 0.25929, -0.54325, 1.2616, -1.7981, 1.4529, -0.43921, 0.0),
    5: (1.0, -0.32181, -0.20391, 0.064304, 0.69143, -3.6078, 4.9395, -2.9799),
    6: (-99.0, -0.20839, -0.053285, 0.20902, -0.35146, 0.2936, -0.13678, 0.027386),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.21, 1.516),  # 1
    (INF, 0.05, None),
    (1.3286, 0.7905, 1.537),
    (3.6753, 1.6364, None),
    (-4.7299, 0.4781, 1.622),  # 5
    (11.2549, 1.1212, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009680B2/embodiment-3")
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
