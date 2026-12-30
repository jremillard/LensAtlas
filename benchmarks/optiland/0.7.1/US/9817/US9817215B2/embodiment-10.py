"""Miniature camera lens, 6 elements, 1.58 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.079  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-26.2, 0.123, -0.0738, 0.0322, -0.00795, -5e-05, 0.000364),
    2: (-116.0, 0.205, -0.157, -0.0145, 0.12, -0.0988, 0.0314),
    3: (2.72, 0.028, -1.1, 1.22, -2.15, 0.661, -0.512),
    4: (9.13, -0.117, -0.773, 0.2, -6.81, -3.42, -0.851),
    6: (19.5, 0.00883, -0.145, -0.147, 0.339, 0.286, 2.56e-08),
    7: (-19.5, -0.778, -0.2, 0.829, -0.688, -1.65, 1.74),
    8: (53.3, -0.477, -1.73, 4.08, -2.29, -0.647, 0.516),
    9: (0.0, -0.319, -0.132, 0.877, -1.36, 1.11, -0.378),
    10: (-99.0, -0.0033, 0.02, -0.128, 0.106, -0.0401, 0.0173),
    11: (-0.799, 0.478, -0.502, 0.45, -0.0632, -0.0404, 0.0108),
    12: (-14.2, -0.242, 0.0527, 0.00968, -0.00112, -0.000524, 1.43e-05),
    13: (-3.57, -0.175, 0.0925, -0.0376, 0.0092, -0.00122, 6.87e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.206, 0.427, 1.545),  # 1
    (-3.222, 0.261, None),
    (1.36, 0.275, 1.545),
    (1.667, 0.083, None),
    (INF, 0.111, None),  # 5
    (4.272, 0.579, 1.545),
    (-1.606, 0.048, None),
    (-5.534, 0.2, 1.651),
    (3.03, 0.107, None),
    (-183.644, 0.759, 1.545),  # 10
    (-0.655, 0.03, None),
    (0.905, 0.303, 1.535),
    (0.417, 0.406, None),
    (INF, 0.11, 1.517),
    (INF, 0.35, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9817215B2/embodiment-10")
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
