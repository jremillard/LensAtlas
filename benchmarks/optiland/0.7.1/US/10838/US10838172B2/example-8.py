"""Miniature camera lens, 6 elements, 6.71 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0322, 0.0039, -0.000103, 0.0101, -0.00875, 0.00443, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0478, 0.0173, -0.109, 0.197, -0.145, 0.0381, 0.0, 0.0, 0.0),
    3: (112.0, 0.0326, 0.0373, -0.132, 0.265, -0.215, 0.0629, 0.0, 0.0, 0.0),
    4: (0.697, 0.044, -0.0362, 0.518, -1.57, 3.03, -2.98, 1.24, 0.0, 0.0),
    5: (-47600.0, 0.0455, -0.278, 0.932, -1.64, 1.57, -0.63, 0.0, 0.0, 0.0),
    6: (-41700.0, -0.00414, -0.044, 0.159, -0.256, 0.246, -0.13, 0.0, 0.0, 0.0),
    7: (0.0, -0.345, 0.0527, 0.454, -1.32, 1.25, 0.92, -2.95, 2.34, -0.652),
    8: (-14.8, -0.249, 0.218, -0.211, 0.191, -0.0853, 0.0138, 0.0, 0.0, 0.0),
    9: (4.75, -0.0159, 0.00966, -0.039, 0.0215, -0.0043, 0.000302, 0.0, 0.0, 0.0),
    10: (-46.0, 0.00982, -0.0432, 0.0234, -0.00861, 0.00174, -0.000147, 0.0, 0.0, 0.0),
    11: (-50.6, -0.0715, 0.0545, -0.0225, 0.00546, -0.000776, 6.11e-05, -2.11e-06, 0.0, 0.0),
    12: (0.0, -0.19, 0.16, -0.0887, 0.0343, -0.00896, 0.00153, -0.000162, 9.63e-06, -2.44e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.433, 0.814, 1.534),  # 1
    (37.712, 0.03, None),
    (13.828, 0.19, 1.658),
    (2.735, 0.344, None),
    (38.298, 0.235, 1.534),  # 5
    (64.495, 0.939, None),
    (12.951, 0.19, 1.554),
    (3.068, 1.254, None),
    (-5.204, 0.19, 1.547),
    (10.468, 0.063, None),  # 10
    (16.421, 0.772, 1.658),
    (-284.204, 0.03, None),
    (INF, 0.11, 1.517),
    (INF, 0.47, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838172B2/example-8")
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
