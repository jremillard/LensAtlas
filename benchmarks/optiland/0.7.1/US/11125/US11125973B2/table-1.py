"""Miniature camera lens, 4 elements, 2.9 mm, f/0.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.4962, -0.02765, 0.04327, -0.06624, 0.05756, -0.02737, 0.00629, -0.00059),
    2: (-2.619, -0.0787, 0.02187, 0.02268, -0.01586, 0.00248, 0.00018, -7e-05),
    3: (-6.344, 0.00103, -0.1551, 0.1348, -0.05344, 0.01445, -0.00278, 0.00025),
    4: (-0.5508, 0.02536, -0.1899, 0.1069, -0.00916, -0.0138, 0.00597, -0.00078),
    5: (92.09, 0.2194, -0.2318, 0.1677, -0.08951, 0.02954, -0.00407, -3e-05),
    6: (-21.43, -0.01058, -0.06557, 0.1884, -0.2026, 0.1095, -0.0289, 0.00294),
    7: (-0.9737, -0.04776, -0.04548, 0.00893, 0.00183, -0.00045, -1.7e-06, -1.7e-14),
    8: (-1.589, 0.06506, -0.1328, 0.06991, -0.02038, 0.00356, -0.00034, 1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.219, 0.72, 1.6174),  # 1
    (2.0, 0.228, None),
    (1.739, 0.59, 1.5354),
    (2.691, 0.394, None),
    (84.0, 0.69, 1.5354),  # 5
    (-2.677, 0.1, None),
    (1.22, 0.513, 1.5354),
    (1.246, 0.665, None),
    (INF, 0.221, 1.5084),
    (INF, 0.511, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11125973B2/table-1")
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
