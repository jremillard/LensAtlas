"""Miniature camera lens, 4 elements, 1.74 mm, f/1.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-8.2519, 0.271, -0.53536, -0.20756, 1.9862, -4.4221, 3.0522, 0.0, 0.0),
    2: (-5.3379, -0.080398, -0.14886, 0.65145, -1.9584, 2.2484, -0.74639, 0.0, 0.0),
    3: (30.0, -0.33156, 0.62645, 1.2284, -4.4176, 3.6678, 0.38441, 0.0, 0.0),
    4: (-1.4813, -0.52632, 0.95407, 0.24471, 0.43118, -10.648, 12.094, 0.0, 0.0),
    6: (-4.119, 0.0056177, -0.79333, 8.9425, -31.963, 51.45, -35.048, 0.0, 0.0),
    7: (-5.7814, -0.29589, 0.84058, 0.52277, -5.6305, 9.8272, -5.6687, 0.0, 0.0),
    8: (-3.4582, 0.1091, 0.19773, -1.5261, 3.759, -5.7303, 5.4046, -2.7843, 0.57781),
    9: (-1.5836, -0.26685, 0.8411, -2.193, 3.3366, -3.0086, 1.4143, -0.14308, -0.095834),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3988, 0.748, 1.54),  # 1
    (-1.5194, 0.03, None),
    (-10.9679, 0.28, 1.66),
    (3.7565, 0.0721, None),
    (INF, 0.2667, None),  # 5
    (-0.471, 0.29, 1.66),
    (-0.8474, 0.03, None),
    (0.5919, 0.6512, 1.54),
    (0.9058, 0.6668, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 2.6851, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11733485B2/table-11")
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
