"""Miniature camera lens, 3 elements, 4.22 mm, f/2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0421, 0.011, -0.029, -0.241, 1.46, -6.07, 13.9, -18.7, 13.7, -4.16),
    2: (18.8821, -0.414, 0.49, -13.2, 79.7, -239.0, 419.0, -440.0, 259.0, -65.7),
    3: (72.6258, -0.0833, 1.07, -16.1, 93.6, -281.0, 495.0, -511.0, 283.0, -62.6),
    4: (-56.4106, 0.268, 1.52, -15.6, 111.0, -478.0, 1310.0, -2200.0, 2090.0, -856.0),
    5: (-99.0, -1.82, 9.66, -44.8, 143.0, -307.0, 439.0, -398.0, 208.0, -47.3),
    6: (53.6574, -0.418, 0.897, -2.13, 3.4, -3.6, 2.5, -1.09, 0.272, -0.0295),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2983, 0.8149, 1.55),  # 1
    (4.0272, 0.0608, None),
    (9.0244, 0.2532, 1.65),
    (9.478, 1.396, None),
    (-1.7714, 0.5902, 1.54),  # 5
    (10.8914, 0.275, None),
    (INF, 0.21, 1.52),
    (INF, 0.2998, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11899168B2/table-7")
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
