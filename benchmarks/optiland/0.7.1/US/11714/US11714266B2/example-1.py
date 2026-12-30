"""Dot projector lens, 3 lenses, 4.5 mm, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.9855, 0.6228, -1.4867, 0.057317, 35.337, -186.67, 405.21, -347.11),
    2: (0.0002, 0.91582, -0.89518, 1.6452, 70.438, -667.59, 1608.8, -1050.9),
    3: (16.4036, 0.15029, -19.782, 522.07, -9210.4, 89922.0, -465450.0, 990170.0),
    4: (-5.286, 0.099159, 1.1029, -116.41, 1626.3, -12207.0, 45279.0, -60913.0),
    5: (4.4258, -0.034852, 0.092948, -4.6911, 54.22, -319.07, 928.35, -1101.7),
    6: (-0.256, -0.048065, 0.012099, -0.52577, 1.9824, -4.6553, 5.455, -2.7607),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0105, 0.5953, 1.63),  # 1
    (4363.97, 0.3477, None),
    (-1.7469, 0.28, 1.63),
    (1.0478, 0.944, None),
    (-1.2566, 0.863, 1.79),  # 5
    (-1.0098, -0.3, None),
    (INF, 700.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11714266B2/example-1")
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
