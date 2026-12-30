"""Zoom lens, 10 elements, 24.7 to 70.3 mm, f/4.6 to 10.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d21
    1: (11.4, 5.839278),
    2: (3.73, 32.398766),
    3: (1.6, 53.382853),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (3.58997, 0.000257337, 2.81184e-06, 6.30588e-08, 2.10084e-09),
    19: (3.58997, -1.41948e-05, 8.21064e-07, -3.15838e-08, 4.0665e-10),
}  # fmt: skip


def rows(d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (68.674, 1.54, 1.712995),  # 1
        (9626.637, 0.61, None),
        (-48.948, 1.0, 1.620041),
        (143.54, 1.0, None),
        (-62.552, 1.48, 1.834),  # 5
        (-28.809, 0.2, None),
        (-27.238, 1.0, 1.563839),
        (475.128, 0.55, None),
        (70.013, 1.0, 1.72727),
        (53.097, 0.64, None),  # 10
        (-58.004, 3.4, 1.51633),
        (-6.932, 1.58, 1.799516),
        (-12.693, 0.94, None),
        (-54.56, 2.3, 1.48749),
        (-9.37, 0.5, None),  # 15
        (INF, 0.1, None),
        (INF, d17, None),
        (-40.603, 2.3, 1.72782),
        (-18.218, 3.12, None),
        (-9.084, 1.7, 1.804),  # 20
        (-76.462, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6493142B1/example-4")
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
