"""Miniature camera lens, 5 elements, 4.9475 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.73137, 0.021043, -0.0021087, 0.014879, -0.01364, 0.0),
    2: (63.414, -0.0092536, 0.040018, -0.052746, 0.011953, 0.0),
    4: (0.0, -0.025029, 0.083666, -0.095937, 0.040994, 0.0),
    5: (6.3117, -0.033108, 0.064702, -0.064244, 0.033962, 0.0),
    6: (0.0, -0.067692, 0.064702, 0.055436, -0.027922, 0.0),
    7: (0.0, 0.029193, -0.1247, 0.077632, -0.018549, 0.0),
    8: (-33.044, 0.059958, -0.047098, -0.033764, 0.035789, -0.0087537),
    9: (-24.258, 0.040732, -0.034555, 0.0083201, -0.00066003, -1.1978e-05),
    10: (-4.493, -0.061268, 0.017272, -0.0039021, 0.00052804, -2.8354e-05),
    11: (-6.2953, -0.030681, 0.0054197, -0.00092536, 5.893e-05, -8.3315e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.649, 0.692, 1.534),  # 1
    (-17.857, 0.05, None),
    (INF, 0.06, None),
    (-33.464, 0.4, 1.614),
    (3.069, 0.66, None),  # 5
    (5.521, 0.435, 1.534),
    (7.247, 0.324, None),
    (-2.864, 0.838, 1.614),
    (-3.554, 0.05, None),
    (2.093, 0.891, 1.534),  # 10
    (1.634, 0.3, None),
    (INF, 0.3, 1.517),
    (INF, 0.709, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9442271B2/table-10")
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
