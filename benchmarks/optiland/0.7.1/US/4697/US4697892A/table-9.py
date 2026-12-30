"""Projection lens for a television tube, 102.3 mm, F/1.13. Optiland 0.7.1.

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
    2: (1.326, 8.17e-08, 2.51e-12, 4.66e-16, 3.12e-21),
    4: (0.01, 3.31e-07, 5.71e-11, -4.96e-15, 3.2e-18),
    8: (0.01, 6.07e-07, 6.32e-10, -5.41e-13, 2.7e-16),
    9: (0.01, -1.28e-06, -9.12e-11, 9.06e-13, -6.9e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (219.098, 9.104, 1.491),  # 1
    (373.597, 122.0, None),
    (67.227, 16.052, 1.491),
    (178.945, 5.068, None),
    (93.902, 19.654, 1.516),  # 5
    (-339.234, 28.029, None),
    (INF, 5.0, 1.491),
    (819.971, 27.411, None),
    (-49.111, 2.0, 1.491),
    (INF, 3.140472, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-9")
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
