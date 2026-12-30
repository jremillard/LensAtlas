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
    1: (11.4, 6.021305),
    2: (3.81, 32.63869),
    3: (1.69, 53.786784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (3.58997, 0.0002649, 2.89768e-06, 6.54929e-08, 1.66938e-09),
    19: (3.58997, -1.00585e-05, 6.26019e-07, -2.52009e-08, 3.8187e-10),
}  # fmt: skip


def rows(d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (60.873, 1.43, 1.712995),  # 1
        (386.538, 0.53, None),
        (-59.048, 1.0, 1.806098),
        (311.693, 0.8, None),
        (-58.688, 1.4, 1.834),  # 5
        (-31.218, 0.2, None),
        (-28.619, 1.0, 1.696797),
        (-955.45, 0.55, None),
        (70.657, 1.0, 1.72727),
        (51.724, 0.61, None),  # 10
        (-81.435, 3.4, 1.51633),
        (-6.896, 1.42, 1.799516),
        (-12.249, 1.08, None),
        (-52.209, 2.3, 1.48749),
        (-9.337, 0.5, None),  # 15
        (INF, 0.1, None),
        (INF, d17, None),
        (-40.2, 2.3, 1.72782),
        (-17.938, 3.1, None),
        (-9.016, 1.7, 1.804),  # 20
        (-76.462, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6493142B1/example-2")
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
