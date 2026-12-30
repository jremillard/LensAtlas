"""Miniature camera lens, 6 elements, 1.29303 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-150.0, 0.00041028, -0.00044139, 3.5402e-05, -1.1267e-06, 1.2826e-08),
    4: (-1.2, 0.0077724, 0.0031758, 0.0012543, -0.0002621, 0.0005283),
    8: (-5.5874, 0.010757, -0.0039354, 0.0069493, -0.010753, 0.0049358),
    9: (-2.7545, -0.019753, 0.063093, -0.057279, 0.031369, -0.011042),
    10: (367.1095, 0.0021598, 0.0036372, 0.00078116, -0.00022797, -6.5804e-05),
    11: (-20.1867, 0.0022618, 0.0002566, -6.5855e-05, 4.5729e-05, -4.4022e-05),
    12: (-3.3288, 0.0081143, 0.0001374, 0.00077529, -9.575e-05, 4.5598e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.0, 0.95, 1.77),  # 1
    (3.5, 1.9532, None),
    (9.697, 0.9246, 1.51),
    (1.3963, 1.4346, None),
    (-30.0, 2.6274, 1.85),  # 5
    (-3.9566, 0.691, None),
    (INF, 0.3, None),
    (4.4966, 2.153, 1.51),
    (-0.9, 0.6, 1.64),
    (-31.4259, 0.2195, None),  # 10
    (3.6148, 1.3829, 1.53),
    (-3.1962, 0.0999, None),
    (INF, 0.55, 1.52),
    (INF, 0.4494, None),
    (INF, 0.4, 1.52),  # 15
    (INF, 1.5142, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333856B2/table-7")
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
