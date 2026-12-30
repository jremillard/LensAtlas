"""Wide-angle lens, 9 elements, 1.693 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    7: (9.3788, 0.0002398, -4.7141e-06),
    16: (-20.43, -0.00078752, -3.6927e-05),
    17: (-0.8149, 0.00062717, -4.9594e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.286, 1.0, 1.816),  # 1
    (7.233, 2.718, None),
    (13.882, 0.9, 1.816),
    (5.01, 2.514, None),
    (54.194, 0.8, 1.8061),  # 5
    (5.32, 1.019, None),
    (14.907, 3.0, 1.92286),
    (-6.286, 0.9, 1.83481),
    (-45.046, 4.281, None),
    (6.436, 1.0, 1.59282),  # 10
    (-7.721, 0.0, None),
    (INF, 1.321, None),
    (-3.875, 0.7, 1.92286),
    (16.046, 1.758, 1.6935),
    (-7.926, 0.1, None),  # 15
    (13.584, 2.6, 1.72903),
    (-4.788, 1.0, None),
    (INF, 1.8, 1.51633),
    (INF, 3.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10203487B2/example-6")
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
