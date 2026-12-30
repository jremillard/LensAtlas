"""Miniature camera lens, 4 elements, 1.95 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.097  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-17.9615, 0.030642, -0.0072951, 0.0012109, -0.00012987, 8.262e-06, -2.7182e-07, 3.1667e-09),
    2: (6.3792, 0.11256, -0.074553, 0.11962, -0.11722, 0.064425, -0.017817, 0.0018859),
    4: (-6.9733, -0.096298, 0.32387, -1.1075, 2.0286, -2.1221, 1.1737, -0.26935),
    5: (26.9277, -0.14363, 0.11071, -0.11036, 0.077104, -0.034727, 0.008777, -0.00096168),
    6: (-6.612, 0.008599, -0.00070148, -0.0011257, 0.00052453, -0.00011488, 1.3396e-05, -6.6236e-07),
    7: (-7.9763, 0.0086813, -0.0032359, -0.0025427, 0.0012039, -0.00022194, 2.0108e-05, -7.5337e-07),
    8: (-1.1513, -0.0074705, -0.0041334, -0.00066334, -1.719e-05, -3.676e-06, 2.0842e-05, -3.023e-06),
    9: (-4.4913, -0.015401, 0.013561, -0.0080973, 0.0024632, -0.00028327, 1.6408e-05, -2.8404e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.3375, 0.65, 1.53),  # 1
    (6.6251, 1.2212, None),
    (INF, 0.1525, None),
    (-17.5295, 1.3747, 1.53),
    (-9.6204, 0.3287, None),  # 5
    (1.9273, 2.5097, 1.53),
    (-2.7849, 0.03, None),
    (3.4511, 1.2218, 1.62),
    (1.8713, 0.9759, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.2446, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11099355B2/table-1")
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
