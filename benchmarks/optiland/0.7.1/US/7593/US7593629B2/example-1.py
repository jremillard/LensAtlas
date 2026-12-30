"""Zoom lens, 11 elements, 6.46 to 31 mm, f/3.6 to 5.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d12, d16, d21, d25
    1: (1.0, 18.67, 9.65, 2.5, 7.07),
    2: (9.77, 9.9, 3.17, 12.95, 3.1),
    3: (18.67, 1.0, 1.0, 17.27, 0.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.926, 3.65999e-05, -1.59844e-07, 1.04955e-08, -1.31398e-10),
    8: (-2.087, -0.000170092, -3.06972e-07, -2.40346e-08, 7.41918e-10),
    17: (-0.31, -5.25541e-05, -7.81138e-07, -1.09903e-08, 0.0),
    18: (0.0, 1.68767e-05, -1.18091e-06, -1.08603e-08, 1.355e-10),
}  # fmt: skip


def rows(d6, d12, d16, d21, d25):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (443.279, 1.0, 1.84666),  # 1
        (16.898, 1.8, None),
        (INF, 10.4, 1.834),
        (INF, 0.1, None),
        (38.693, 3.0, 1.7432),  # 5
        (-19.138, d6, None),
        (-15.765, 1.0, 1.8061),
        (22.393, 0.84, None),
        (-201.091, 1.0, 1.8061),
        (11.885, 0.15, None),  # 10
        (14.116, 1.99, 1.84666),
        (-40.776, d12, None),
        (INF, 5.0, None),
        (INF, 5.0, None),
        (24.015, 3.0, 1.48749),  # 15
        (122.275, d16, None),
        (13.611, 4.0, 1.48749),
        (-33.003, 3.79, None),
        (8.449, 2.0, 1.43875),
        (18.766, 1.1, 1.80518),  # 20
        (6.561, d21, None),
        (-22.273, 1.07, 1.84666),
        (-38.737, 1.81, None),
        (15.731, 2.2, 1.497),
        (-27.349, d25, None),  # 25
        (INF, 0.76, 1.54771),
        (INF, 0.55, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7593629B2/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
