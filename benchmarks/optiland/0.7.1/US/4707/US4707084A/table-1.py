"""Projection lens for a television tube, 73.24 mm, F/1.12. Optiland 0.7.1.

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
    1: (0.0, -6.14e-07, 1.54e-10, -1.18e-13, 2.64e-17),
    4: (0.01, 1e-06, 9.29e-10, -5.53e-13, 2.55e-16),
    5: (0.01, -2.75e-07, -1.46e-10, -8.14e-14, 6.55e-17),
    8: (0.01, -2.57e-06, 7.85e-09, -1.49e-11, 1.12e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (115.05, 8.949, 1.491),  # 1
    (183.743, 31.946, None),
    (45.82, 21.028, 1.491),
    (-525.725, 13.865, None),
    (441.896, 10.922, 1.491),  # 5
    (-81.69, 22.318, None),
    (-30.78, 2.0, 1.491),
    (INF, 8.935696, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707084A/table-1")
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
