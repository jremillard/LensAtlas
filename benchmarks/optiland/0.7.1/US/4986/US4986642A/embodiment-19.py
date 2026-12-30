"""Endoscope objective, 14 elements, 1 mm, f/9.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 0.028196, -0.0010679, -0.009419),
    26: (0.0, -0.0095353, 0.013881, -0.003165),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2337, 1.8061),  # 1
    (1.5991, 1.1432, None),
    (1.5569, 0.3735, 1.883),
    (1.7491, 0.3325, None),
    (4.4949, 0.5109, 1.72),  # 5
    (-5.882, 0.1516, None),
    (-3.0884, 0.3524, 1.883),
    (2.3779, 0.7328, 1.64769),
    (-2.0791, 0.126, None),
    (-5.7663, 0.3389, 1.883),  # 10
    (1.2176, 0.3996, 1.61293),
    (-25.4187, 0.2875, None),
    (INF, 0.1551, None),
    (-1.2876, 0.0982, 1.7725),
    (-1.5787, 0.6155, 1.6727),  # 15
    (-1.9929, 0.3249, None),
    (-1.9919, 0.5966, 1.56384),
    (-3.1955, 0.0932, None),
    (INF, 0.2331, 1.51633),
    (INF, 0.5639, None),  # 20
    (7.1534, 0.6527, 1.53256),
    (-1.7845, 0.2331, 1.84666),
    (-2.809, 0.0466, None),
    (3.3785, 0.7366, 1.72916),
    (-3.5129, 0.2331, 1.72825),  # 25
    (14.5134, 1.2613, None),
    (INF, 1.1981, 1.54869),
    (INF, 0.6993, 1.51633),
    (INF, 3.5981, 1.695),
    (INF, 0.0009, None),  # 30
    (INF, 0.5044, 1.695),
    (INF, 0.0007, None),
    (INF, 0.2331, 1.51633),
    (INF, -0.1994205, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-19")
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
