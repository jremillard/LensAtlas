"""Zoom lens, 6 elements, 30.5 to 87 mm, f/4.62 to 11.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d12
    1: (2.636, 4.29, 17.148, 6.891),
    2: (9.81, 0.484, 7.321, 31.533),
    3: (21.425, 0.8, 1.0, 69.988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.04241, -1.95169e-06, -5.29827e-08, 1.31657e-09, -1.16614e-11),
    3: (0.0, -3.73845e-05, 4.21185e-07, -9.35462e-09, 8.25452e-11),
    9: (0.0, 5.79527e-05, -2.68017e-07, 4.14949e-08, -2.00555e-09),
    10: (2.28144, 5.91867e-05, -9.37737e-07, 1.10034e-08, -5.1776e-11),
}  # fmt: skip


def rows(d2, d4, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (14.265, 2.877, 1.48749),  # 1
        (16.408, d2, None),
        (-40.18, 5.0, 1.84666),
        (-33.347, d4, None),
        (INF, 1.363, None),  # 5
        (-12.206, 1.5, 1.84666),
        (-24.83, 0.2, None),
        (111.808, 4.395, 1.7432),
        (-13.524, d9, None),
        (-28.673, 0.3, 1.52288),  # 10
        (-28.814, 1.5, 1.48749),
        (34.894, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014265A/embodiment-7")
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
