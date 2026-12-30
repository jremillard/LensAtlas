"""Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00010916, 5.5423e-08, -2.091e-08, 4.3745e-11),
    14: (0.0, -1.8124e-05, -2.6403e-07, 4.4781e-09, -3.1702e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1000.0, 1.61, 1.59),  # 1
    (9.691, 3.01, None),
    (35.14, 4.07, 1.84666),
    (-39.336, 0.35, None),
    (20.213, 1.53, 1.8),  # 5
    (8.467, 2.19, None),
    (35.919, 4.59, 1.84),
    (115.979, 11.25, None),
    (-76.231, 6.23, 1.804),
    (-17.675, 0.1, None),  # 10
    (86.435, 1.5, 1.84666),
    (12.255, 8.93, 1.7725),
    (-60.601, 0.1, None),
    (14.034, 5.53, 1.6691),
    (3881.363, 5.01, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, 0.001047008, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513045A/table-4")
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
