"""Projection lens, 15 elements, focal length 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.0, 0.01404, 0.001596, -0.0007808, 9.079e-05, 7.207e-07, -6.669e-07, -1.103e-08, 3.218e-09, 5.596e-10, -5.199e-11),
    2: (-1.0, 0.01843, -0.002058, 0.0002051, -2.416e-05, -2.521e-06, 1.784e-07, 6.377e-08, -4.543e-09, -9.131e-12, -3.341e-12),
    19: (0.0, 0.0, -0.004477, 0.0002586, -2.264e-05, -8.441e-05, -6.405e-07, -8.751e-08, -2.49e-09, 0.0, 0.0),
    20: (0.0, 0.0, 0.005317, -0.0002494, 1.353e-05, 4.643e-05, 4.689e-07, 6.702e-08, 1.92e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-11.377, 1.115, 1.491),  # 1
    (51.081, 1.524, None),
    (9.705, 0.478, 1.713),
    (5.238, 1.152, None),
    (9.025, 0.478, 1.773),  # 5
    (3.925, 2.068, None),
    (-232.72, 0.39, 1.806),
    (3.84, 2.724, None),
    (7.856, 1.115, 1.773),
    (2.782, 1.834, 1.689),  # 10
    (-46.823, 1.593, None),
    (INF, 0.0, None),
    (10.601, 1.318, 1.847),
    (-13.723, 0.211, None),
    (-7.464, 0.655, 1.773),  # 15
    (6.765, 0.048, None),
    (3.778, 1.013, 1.487),
    (-4.802, 0.048, None),
    (-10.986, 0.478, 1.51),
    (-20.68, 0.092, None),  # 20
    (57.342, 0.191, 1.773),
    (3.146, 1.374, 1.497),
    (-4.625, 0.048, None),
    (-17.109, 0.207, 1.805),
    (4.653, 1.239, 1.497),  # 25
    (-6.82, 0.186, None),
    (8.395, 1.45, 1.497),
    (-4.721, 1.481, None),
    (INF, 4.101, 1.517),
    (INF, 0.01464303, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7663806B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
