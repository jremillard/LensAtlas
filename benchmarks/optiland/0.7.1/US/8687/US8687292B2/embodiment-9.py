"""Miniature camera lens, 6 elements, 3.2 mm, f/2.15. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.52664, -0.11422, 0.25456, -0.52149, 0.41126, -0.15035, 0.0, 0.0),
    2: (-5.9283, -0.11773, 0.87307, -1.8891, 1.8307, -0.6795, 0.0, 0.0),
    4: (-3.553, -0.15036, 0.83271, -1.7372, 1.8507, -0.70115, 0.0, 0.0),
    5: (0.0, -0.15013, -0.039042, 0.21926, -0.27683, -0.18952, 0.65005, 0.0),
    6: (0.0, -0.26119, -0.045031, -0.097777, 0.16233, 0.22136, -0.17167, 0.0),
    7: (-19.743, -0.28064, -0.064552, -0.031606, 0.25031, -0.095452, -0.032762, 0.0),
    8: (-2.6923, -0.37062, 0.092214, 0.48736, -0.69313, 0.53321, -0.1659, 0.0),
    9: (0.40053, -0.28757, 0.3005, 0.0018422, -0.11638, 0.053399, 0.008093, 0.0),
    10: (-16.497, 0.077593, -0.1509, 0.0888, -0.032254, -0.00086395, 0.0020994, 0.0),
    11: (-20.0, 0.23871, -0.36866, 0.30707, -0.17296, 0.060413, -0.011504, 0.00089606),
    12: (-5.008, -0.20185, 0.03109, 0.018593, -0.0099549, 0.0022881, -0.00023623, -7.123e-06),
    13: (-2.866, -0.17479, 0.097308, -0.042893, 0.012945, -0.0024451, 0.00025696, -1.1525e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.015, 0.25, 1.64),  # 1
    (1.652, 0.189, None),
    (INF, -0.13, None),
    (1.654, 0.44, 1.542),
    (INF, 0.287, None),  # 5
    (-14.818, 0.391, 1.535),
    (-4.322, 0.285, None),
    (-0.905, 0.279, 1.64),
    (-1.79, 0.03, None),
    (2.157, 0.5, 1.535),  # 10
    (-59.694, 0.216, None),
    (1.62, 0.754, 1.535),
    (1.177, 0.45, None),
    (INF, 0.2, 1.517),
    (INF, 0.408, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8687292B2/embodiment-9")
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
