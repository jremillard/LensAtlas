"""Rear projection lens with a prism that folds the light, 13.13 mm F/2.4, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.66  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.4638, 4.79852e-06, -1.81462e-09, 2.59057e-13, 1.0365e-16, -3.76804e-20),
    2: (-5.97137, 9.50835e-06, -1.31973e-09, -3.86301e-12, 2.07344e-15, -3.77595e-19),
    12: (21.3547, 4.81036e-06, -2.79251e-08, -9.65357e-11, 1.5701e-13, 0.0),
    13: (1.64561, 1.37014e-05, -1.54358e-08, -1.05918e-10, 2.5458e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (235.02315, 5.2644, 1.4914),  # 1
    (44.22783, 10.2816, None),
    (56.0469, 3.0, 1.717),
    (32.14804, 13.0368, None),
    (227.07816, 2.46, 1.60729),  # 5
    (28.47818, 12.5773, None),
    (INF, 55.0, 1.5168),
    (INF, 2.0, None),
    (57.85397, 12.0, 1.74),
    (-195.48217, 2.6193, None),  # 10
    (INF, 21.2399, None),
    (-90.74771, 2.5031, 1.4914),
    (-93.2943, 1.03, None),
    (72.33849, 11.2064, 1.4931),
    (-28.32637, 0.2, None),  # 15
    (-46.04868, 2.8, 1.80518),
    (35.04837, 0.0301, 1.514),
    (35.04837, 13.9716, 1.5168),
    (-49.49406, 6.1349, None),
    (102.6712, 5.9907, 1.74),  # 20
    (-102.68094, 3.5, None),
    (INF, 0.3, 1.5168),
    (INF, 29.5, 1.6779),
    (INF, 2.6, 1.5168),
    (INF, 6.863861, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6624952B2/example-3")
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
