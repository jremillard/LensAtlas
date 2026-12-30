"""Miniature camera lens, 7 elements, 3.597 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.18974, 0.010913, -0.058211, 0.27189, -0.62364, 0.76274, -0.49056, 0.11524),
    2: (3.1839, -0.62605, 0.67539, 0.21449, -1.9557, 2.5032, -1.3856, 0.26568),
    3: (-2.0785, -0.51906, 0.14163, 2.5219, -6.5036, 7.6964, -4.5099, 1.0778),
    4: (3.7145, -0.1462, -0.39429, 2.2922, -4.965, 5.3951, -2.8878, 0.60839),
    5: (-99.0, -0.023075, -0.30102, 1.367, -5.1738, 10.358, -11.315, 5.1759),
    6: (99.0, -0.16826, 0.17248, -0.29163, 0.13055, -0.0061783, -0.44768, 0.4579),
    7: (-26.304, -0.50709, 0.91881, -3.4949, 9.3463, -13.19, 9.3099, -2.6224),
    8: (99.0, -0.4921, 0.60406, -0.9888, 1.5652, -1.2692, 0.48093, -0.068887),
    9: (-7.863, -0.24719, 1.3188, -2.6361, 2.7207, -1.5203, 0.4394, -0.051761),
    10: (-4.0896, -0.0050741, 0.65829, -1.3489, 1.234, -0.58938, 0.14368, -0.014181),
    11: (-31.009, 0.14645, -0.32722, 0.26079, -0.14795, 0.051607, -0.0091309, 0.00061818),
    12: (99.0, 0.11432, -0.19265, 0.095598, -0.023134, 0.0023858, -5.5552e-06, -9.8502e-06),
    13: (12.654, -0.30621, 0.17403, -0.036959, 0.001118, 0.00088795, -0.0001468, 7.138e-06),
    14: (-13.646, -0.20622, 0.1194, -0.037985, 0.0058747, -0.0003606, 2.6982e-06, 2.2936e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.386, 0.614, 1.5439),  # 1
    (2.197, 0.04, None),
    (1.776, 0.225, 1.6607),
    (2.008, 0.305, None),
    (49.115, 0.291, 1.5439),  # 5
    (-213.356, 0.125, None),
    (9.648, 0.27, 1.7139),
    (107.974, 0.123, None),
    (-1.226, 0.26, 1.7002),
    (-1.523, 0.083, None),  # 10
    (2.248, 0.424, 1.5439),
    (-651.26, 0.33, None),
    (-11.996, 0.262, 1.5348),
    (1.845, 0.4, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.323, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11262548B2/table-9")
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
