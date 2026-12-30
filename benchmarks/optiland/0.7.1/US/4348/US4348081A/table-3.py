"""Projection lens for a television tube, 86.16 mm, F/0.85. Optiland 0.7.1.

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
    1: (1.326, -7.128e-07, -1.678e-11, -4.786e-14, -1.534e-18),
    4: (-5.183, -1.335e-07, -6.192e-12, 4.477e-15, 1.575e-18),
    6: (0.01, -5.7e-07, -1.348e-10, 1.831e-14, 1.097e-17),
    7: (-5.599, -1.224e-05, 9.949e-09, -5.961e-12, 1.8e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (93.86, 12.84, 1.492),  # 1
    (21986.96, 43.32, None),
    (125.08, 26.3, 1.492),
    (-102.57, 0.33, None),
    (186.4, 9.24, 1.492),  # 5
    (1566.49, 36.72, None),
    (-38.11, 2.0, 1.492),
    (INF, 0.07, None),
    (INF, 9.0, 1.501),
    (INF, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348081A/table-3")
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
