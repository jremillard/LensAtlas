"""Zoom lens, 8 elements, 6.006 to 17.999 mm, f/2.81 to 4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d10, d11, d16, d18
    1: (0.79862, 13.68612, 7.73864, 1.69904, 3.54003),
    2: (7.41546, 7.06296, 4.51502, 5.23999, 3.22246),
    3: (13.08585, 1.39894, 1.19986, 10.27759, 1.50021),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00027926, -5.5281e-06, -3.0031e-07),
    12: (0.0, -0.00010549, -1.1474e-06, -5.2653e-08),
    13: (0.0, -4.5663e-05, 6.3255e-06, -3.7416e-07),
    17: (0.0, -0.0003469, 2.1996e-06, -1.8422e-07),
}  # fmt: skip


def rows(d6, d10, d11, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (31.1674, 1.0, 1.80518),  # 1
        (10.0082, 2.8, None),
        (INF, 12.0, 1.8061),
        (INF, 0.3, None),
        (38.3752, 3.3, 1.7725),  # 5
        (-19.0539, d6, None),
        (-27.7782, 1.0, 1.8061),
        (5.9968, 0.7, None),
        (8.0742, 2.3, 1.7552),
        (-358.1053, d10, None),  # 10
        (INF, d11, None),
        (8.46, 2.5, 1.7432),
        (-116.759, 0.15, None),
        (8.806, 3.0, 1.60311),
        (-40.0, 0.7, 1.84666),  # 15
        (4.6054, d16, None),
        (6.7337, 1.97, 1.6935),
        (14.182, d18, None),
        (INF, 1.9, 1.54771),
        (INF, 0.8, None),  # 20
        (INF, 0.75, 1.51633),
        (INF, 1.3596, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771432B2/example-2")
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
