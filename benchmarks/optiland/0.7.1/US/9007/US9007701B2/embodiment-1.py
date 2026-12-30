"""Miniature camera lens, 3 elements, 1.66 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.083  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.285089, 0.809493, -6.55865, 24.6357, -32.3734, 3.3875e-05, 0.0),
    2: (0.0, 1.20102, 7.77921, -63.5544, 502.402, 3.37193e-05, 0.0, 0.0),
    4: (-1.0, 0.0578415, 0.776011, -13.6539, 38.5854, 3.37163e-05, 0.0, 0.0),
    5: (-1.0, -0.188878, 1.11509, -10.8805, 24.7055, -24.6511, 3.35488e-05, 0.0),
    7: (-9.55189, -0.273318, 0.322964, -4.00107, 17.8682, -49.7574, -10.3708, 163.915),
    8: (-1.0, -2.44182, 8.21349, -21.2531, 27.7632, -14.3663, 5.50714, 3.40698e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.024749, 0.26, 1.64),  # 1
    (0.627784, 0.244, None),
    (INF, 0.037, None),
    (5.388287, 0.763, 1.544),
    (-0.534619, -0.12, None),  # 5
    (INF, 0.15, None),
    (0.917181, 0.23, 1.64),
    (0.508399, 0.6, None),
    (INF, 0.3, 1.517),
    (INF, 0.59, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9007701B2/embodiment-1")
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
