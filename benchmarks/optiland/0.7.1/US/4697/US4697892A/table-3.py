"""Projection lens for a television tube, 102.79 mm, F/1. Optiland 0.7.1.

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
    2: (1.326, 1.31e-07, -1.5e-11, 3.85e-15, -1.56e-19),
    3: (0.01, -8.61e-08, -3.41e-11, 6.93e-15, -4.18e-18),
    6: (0.01, 4.01e-07, 9.31e-11, -5.68e-14, 1.2e-17),
    7: (0.01, -4.75e-06, 3.32e-09, -1.46e-12, 8.91e-17),
    8: (0.01, -3.95e-07, 3.78e-10, -1.28e-13, 2.72e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (324.07, 9.1, 1.491),  # 1
    (1415.0, 122.0, None),
    (63.69, 22.35, 1.491),
    (308.43, 3.83, None),
    (117.49, 13.07, 1.491),  # 5
    (-421.74, 55.36, None),
    (-49.78, 2.0, 1.491),
    (52488.91, 4.668773, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-3")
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
