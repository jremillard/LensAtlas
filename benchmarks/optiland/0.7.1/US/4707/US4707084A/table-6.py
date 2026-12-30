"""Projection lens for a television tube, 77.744 mm, F/1.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.01, 4.8e-07, -1.63e-10, 1.39e-13, -2.07e-17),
    3: (-1.0, 8.94e-08, 7.05e-12, 8.57e-15, -3.18e-17),
    4: (0.01, 3.14e-07, 8.71e-11, -1.36e-13, 0.0),
    6: (0.0, 1.59e-07, 2.77e-10, -7.11e-14, -9.9e-18),
    7: (-1.0, -6.87e-06, 3.95e-09, -4.06e-12, 6.38e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (864.113, 6.243, 1.491),  # 1
    (172.923, 37.868, None),
    (56.297, 26.966, 1.491),
    (-400.05, 11.382, None),
    (187.805, 16.248, 1.491),  # 5
    (-107.571, 45.408, None),
    (-42.673, 2.0, 1.491),
    (INF, 7.099335, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707084A/table-6")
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
