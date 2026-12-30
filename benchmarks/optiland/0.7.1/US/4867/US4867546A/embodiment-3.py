"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.038819, -0.0023129),
    10: (0.0, 0.042299, -0.015892),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.249, 0.431, 1.51633),  # 1
    (0.5336, 0.7004, None),
    (INF, 0.1616, None),
    (-5.1135, 0.9698, 1.58913),
    (-1.1946, 0.1078, None),  # 5
    (431.8244, 0.9698, 1.58913),
    (-3.3672, 0.1078, None),
    (2.4551, 1.6164, 1.618),
    (-1.6551, 0.3664, 1.84666),
    (10.706, 0.3668, None),  # 10
    (1.7661, 1.0237, 1.51633),
    (INF, -0.05893721, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867546A/embodiment-3")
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
