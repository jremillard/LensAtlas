"""Projection lens, 11 elements, 8.368 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.42  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.820769, 6.85213e-06, -2.86447e-09, 1.5019e-12, -1.94563e-16),
    2: (-0.800748, 6.07445e-06, -3.2156e-09, 9.11092e-13, -1.70848e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (279.112, 7.9, 1.49018),  # 1
    (279.112, 1.65, None),
    (75.173, 3.54, 1.7859),
    (25.091, 9.22, None),
    (62.401, 3.5, 1.834),  # 5
    (23.965, 11.74, None),
    (-52.261, 3.0, 1.7725),
    (109.727, 4.68, None),
    (58.067, 2.83, 1.84666),
    (36.862, 18.01, 1.61293),  # 10
    (-40.702, 55.96, None),
    (48.468, 3.0, 1.84666),
    (207.724, 11.73, None),
    (INF, 13.32, None),
    (-19.513, 1.01, 1.84666),  # 15
    (29.283, 6.84, 1.48749),
    (-20.093, 0.47, None),
    (62.223, 5.46, 1.48749),
    (-29.213, 0.3, None),
    (92.477, 4.19, 1.69895),  # 20
    (-63.528, 11.32, None),
    (INF, 23.0, 1.51633),
    (INF, 2.75, None),
    (INF, 3.0, 1.51633),
    (INF, 0.02741045, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6542316B2/embodiment-3")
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
