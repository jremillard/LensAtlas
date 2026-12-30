"""Projection lens, 9 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.8825237, 0.019720744, -0.0023931505, 0.0002487365, -1.2707376e-05),
    2: (0.043172, 0.014720878, -0.0021211266, 0.00010629315, -2.8746961e-06),
    10: (0.5103471, 0.022200056, -0.0037150194, 0.00034031675, 1.6482618e-05),
    11: (8.5647647, 0.067276717, 0.0046687338, -0.00022320421, -1.4655263e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.385, 0.362, 1.49018),  # 1
    (7.916, 0.317, None),
    (3.608, 0.208, 1.80518),
    (1.905, 0.966, None),
    (-23.462, 0.176, 1.51633),  # 5
    (2.5, 4.144, None),
    (INF, 0.679, None),
    (3.061, 0.36, 1.84666),
    (19.069, 1.63, None),
    (-5.337, 0.136, 1.49018),  # 10
    (-4.774, 0.091, None),
    (-14.121, 0.411, 1.51633),
    (-2.114, 0.091, 1.7847),
    (2.71, 0.752, 1.497),
    (-2.652, 0.018, None),  # 15
    (4.887, 0.798, 1.497),
    (-2.798, 0.78, None),
    (INF, 3.122, 1.51633),
    (INF, 0.014, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7280285B2/embodiment-1")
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
