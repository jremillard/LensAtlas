"""Projection television lens with a thin correction lens, 6 lenses, f = 78.25 mm. Optiland 0.7.1.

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

POSITIONS = {  # d10
    1: (34.06,),
    2: (35.29,),
    3: (34.4,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -6.915e-07, -3.24e-10, -1.245e-13, -3.111e-17, 4.997e-20, -2.346e-23),
    2: (0.0, -3.031e-07, -1.899e-10, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 3.387e-06, -1.011e-10, -1.141e-13, 1.345e-16, -2.782e-19, 9.852e-23),
    10: (0.0, 3.964e-06, 4.331e-10, -5.884e-13, 3.546e-16, -7.876e-20, -6.164e-23),
    11: (0.0, -6.488e-06, 1.265e-08, 1.142e-11, 2.181e-15, 2.972e-18, -1.388e-21),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (76.197, 13.0, 1.491),  # 1
        (-472.688, 10.334, None),
        (-81.639, 4.0, 1.62),
        (90.843, 0.066, None),
        (91.468, 21.1, 1.517),  # 5
        (-91.468, 0.13, None),
        (84.108, 19.2, 1.589),
        (-120.724, 12.366, None),
        (-80.743, 6.14, 1.491),
        (-105.033, d10, None),  # 10
        (-40.818, 4.0, 1.491),
        (-44.0, 3.0, 1.443),
        (INF, -0.2958725, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-5")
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
