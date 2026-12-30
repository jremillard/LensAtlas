"""Miniature camera lens, 4 elements, 5.415 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.00595, 0.0126, 0.00866, -0.0183, 0.0359, 0.0, 0.0),
    2: (22.8, 0.0741, 0.0303, 0.0149, -0.119, 0.0, 0.0, 0.0),
    3: (0.0, 0.167, 0.0237, -0.136, 0.0413, -0.00936, 0.0112, 0.0),
    4: (9.92, 0.173, 0.0917, -0.21, 0.0917, 0.704, 0.0, 0.0),
    5: (14.8, -0.0665, -0.0295, 0.0132, -0.0013, -0.000747, -0.00488, 0.0),
    6: (3.45, -0.0539, 0.00472, -0.00125, -6.6e-05, 7.36e-05, -1.21e-05, 0.0),
    7: (-6960.0, -0.0738, 0.0625, -0.0285, 0.00753, -0.00115, 9.53e-05, -3.34e-06),
    8: (-4.61e+28, -0.132, 0.0795, -0.024, 0.0039, -0.000325, 1.07e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.239, 0.612, 1.547),  # 1
    (7.613, 0.03, None),
    (163.03, 0.236, 1.658),
    (3.488, 1.585, None),
    (-5.127, 1.265, 1.547),  # 5
    (4.907, 0.125, None),
    (28.221, 0.71, 1.642),
    (-49.849, 0.03, None),
    (INF, 0.11, 1.517),
    (INF, 0.48, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838172B2/example-2")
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
