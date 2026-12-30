"""Miniature camera lens, 4 elements, 2.94 mm, f/0.97. Optiland 0.7.1.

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
    1: (-0.5908, -0.02889, 0.04367, -0.06635, 0.05756, -0.02734, 0.0063, -0.00059),
    2: (-2.613, -0.07813, 0.02221, 0.02286, -0.01587, 0.00244, 0.00017, -6e-05),
    3: (-5.692, 0.00374, -0.156, 0.1348, -0.05344, 0.01445, -0.00278, 0.00025),
    4: (-1.129, 0.02072, -0.1892, 0.1072, -0.00916, -0.0138, 0.00597, -0.00078),
    5: (92.09, 0.221, -0.2297, 0.1671, -0.09016, 0.02971, -0.00407, -3e-05),
    6: (-22.67, -0.00272, -0.06494, 0.1875, -0.203, 0.1096, -0.0289, 0.00294),
    7: (-0.9848, -0.04975, -0.04395, 0.0088, 0.00184, -0.00045, -1.7e-06, -1.7e-14),
    8: (-0.8566, 0.01756, -0.1262, 0.06884, -0.02031, 0.00356, -0.00034, 1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.205, 0.72, 1.6174),  # 1
    (2.0, 0.254, None),
    (1.674, 0.549, 1.5354),
    (2.527, 0.428, None),
    (84.0, 0.658, 1.5354),  # 5
    (-2.795, 0.1, None),
    (1.22, 0.517, 1.5354),
    (1.249, 0.675, None),
    (INF, 0.221, 1.5084),
    (INF, 0.512, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11125973B2/table-3")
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
