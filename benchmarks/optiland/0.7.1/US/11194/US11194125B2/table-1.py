"""Miniature camera lens, 3 elements, 3.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1718, 0.010254, 0.030138, -0.031064, -0.16727, 2.2603, -8.474, 16.178, -15.686, 6.2594),
    2: (10.6865, 0.017691, -0.10452, 1.2123, -8.7076, 38.492, -106.62, 180.09, -169.31, 68.147),
    3: (-99.0, -0.80842, 7.7994, -87.707, 784.8, -5258.2, 23632.0, -65712.0, 99793.0, -61409.0),
    4: (50.0, 0.48225, 0.6703, -18.222, 219.24, -1717.8, 8538.1, -25903.0, 43625.0, -31188.0),
    5: (-99.0, 0.055793, -0.24684, 1.7817, -7.1271, 17.385, -24.781, 19.027, -6.2447, 0.18396),
    6: (50.0, -0.071242, 0.1103, -1.3744, 6.7488, -19.091, 32.878, -33.786, 18.989, -4.4811),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.981, 0.6128, 1.53),  # 1
    (3.1953, 0.7231, None),
    (-2.3592, 0.24, 1.62),
    (41.5979, 0.6052, None),
    (-9.832, 0.2932, 1.53),  # 5
    (17.6092, 0.4153, None),
    (INF, 0.21, 1.52),
    (INF, 0.4, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11194125B2/table-1")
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
