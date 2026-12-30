"""Projection television lens corrected for color, with 5 lenses, f = 102.4 mm. Optiland 0.7.1.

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
    2: (1.33, 1.16e-07, -1.99e-11, 4.75e-15, -3.98e-19),
    4: (-0.01, 3.74e-07, 7.74e-11, -1.94e-14, 2.38e-18),
    7: (0.01, -1.21e-07, -2.74e-11, -4.28e-15, -1.17e-18),
    9: (0.01, -4.07e-06, 2.43e-09, -6.53e-13, 8.65e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 9.104, 1.491),  # 1
    (-433.416, 122.0, None),
    (67.75, 24.273, 1.491),
    (-1354.407, 2.686, None),
    (-5885.635, 7.0, 1.589),  # 5
    (147.912, 0.411, None),
    (97.363, 18.0, 1.491),
    (-168.433, 55.271, None),
    (-48.009, 2.0, 1.491),
    (INF, 2.053502, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815831A/table-3")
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
