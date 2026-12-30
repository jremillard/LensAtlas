"""Zoom projection lens, 11 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.4131, -0.13992, 0.0095225, 0.013179, -0.0044864),
    13: (-0.0395, -0.022704, 0.0033623, -7.5512e-05, -0.0011795),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.52, 0.0557, 1.70336),  # 1
    (0.9535, 0.2888, None),
    (-5.8498, 0.0395, 1.67005),
    (2.3556, 0.4881, None),
    (314.1502, 0.1344, 1.77691),  # 5
    (-3.3862, 0.0093, None),
    (1.9315, 0.3131, 1.835),
    (-1.5514, 0.0395, 1.835),
    (-4.7592, 0.6985, None),
    (1.4598, 0.1511, 1.49482),  # 10
    (-1.9515, 0.0127, None),
    (3.8888, 0.0697, 1.835),
    (0.8715, 0.2215, None),
    (-0.5144, 0.0395, 1.83499),
    (5.2763, 0.3202, 1.52536),  # 15
    (-0.7157, 0.0093, None),
    (-24.0001, 0.2953, 1.58653),
    (-1.0818, 0.0139, None),
    (3.2535, 0.2384, 1.835),
    (-4.2, 0.4645, None),  # 20
    (INF, 1.3007, 1.51633),
    (INF, -0.003354, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7542213B2/table-11")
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
