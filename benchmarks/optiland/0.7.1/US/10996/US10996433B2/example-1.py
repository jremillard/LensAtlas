"""Dot projector lens, 2 lenses, 3.19 mm, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.2124, -0.31511, -0.47845, 1.1704, -3.5529, 3.1022),
    2: (-3.9909, -0.19839, 0.027878, -0.10343, 0.077254, -0.0072984),
    3: (5.0, -0.0045669, 0.082476, -0.080116, 0.051704, -0.01854),
    4: (-0.4633, 0.016442, 0.014075, 0.021974, -0.012275, -0.00078684),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.4634, 0.5679, 1.53),  # 1
    (-6.1509, 0.05, None),
    (-9.8778, 0.9076, 1.53),
    (-1.3962, 0.05, None),
    (INF, 0.0, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996433B2/example-1")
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
