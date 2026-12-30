"""Miniature camera lens, 5 elements, 3.278 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.11405, 0.0045473, 0.18743, -1.7454, 10.346, -38.0, 87.394, -122.6, 95.96, -32.235),
    2: (5.2943, -0.0056079, 0.13325, -1.8296, 12.634, -53.549, 138.01, -212.27, 178.18, -62.911),
    3: (99.0, -0.32576, 0.90471, -5.649, 16.801, -28.207, 18.508, 15.373, -37.246, 20.32),
    4: (-12.132, -0.34277, 1.8084, -7.4571, 19.926, -36.034, 44.135, -35.131, 16.266, -3.2773),
    5: (69.052, -0.36341, 1.2976, -3.5404, 7.9513, -15.652, 23.582, -22.932, 12.43, -2.8371),
    6: (99.0, -0.35991, 0.18455, -0.81962, 3.5943, -9.1868, 13.847, -12.405, 6.146, -1.2848),
    7: (-12.399, -0.067513, -0.24736, 0.23671, 0.3315, -1.1293, 1.4868, -1.1717, 0.61425, -0.22208),
    8: (-1.4151, 0.20066, -0.34456, 0.23739, 0.29269, -0.90956, 1.149, -0.855, 0.39201, -0.10886),
    9: (-99.0, -0.34507, -0.10598, 0.68741, -0.87971, 0.66457, -0.3307, 0.11062, -0.024631, 0.0035059),
    10: (-4.1211, -0.32018, 0.34274, -0.27389, 0.164, -0.073164, 0.023912, -0.0055885, 0.00090133, -9.4595e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.408, 0.478, 1.5444),  # 1
    (4.301, 0.485, None),
    (255.128, 0.15, 1.677),
    (3.299, 0.081, None),
    (12.079, 0.48, 1.5903),  # 5
    (12.932, 0.153, None),
    (5.021, 0.884, 1.5476),
    (-1.098, 0.144, None),
    (3.434, 0.411, 1.5626),
    (0.753, 0.478, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.449, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12585089B2/embodiment-2")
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
