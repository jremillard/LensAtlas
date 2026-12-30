"""Zoom lens, 10 elements, 6.26 to 17.69 mm, f/3.6 to 3.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.31  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19, d23
    1: (1.0, 10.13, 5.92, 1.0, 0.028431),
    2: (9.07, 2.07, 2.5, 4.41, 0.028545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.2750196, -9.9714357e-06, 2.6765148e-06, 5.9938045e-07, -5.4641067e-09),
    16: (0.0006706, 0.00021814041, 5.9999762e-06, 2.5575942e-07, 1.126603e-08),
    20: (0.0673228, -0.00021556947, -8.0877758e-06, -1.5269604e-07, 8.827159e-09),
    21: (-0.4473359, 9.3219866e-05, -1.5259534e-05, 4.0228307e-07, -2.0208746e-08),
}  # fmt: skip


def rows(d8, d13, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (54.7183, 0.85, 1.92286),  # 1
        (15.2505, 2.5, None),
        (INF, 11.0, 1.83481),
        (INF, 0.1, None),
        (25.163, 3.01, 1.804),  # 5
        (-40.3452, 0.1, None),
        (19.6031, 2.11, 1.72916),
        (38.1494, d8, None),
        (-30.4862, 0.6, 1.6393),
        (6.2305, 1.43, None),  # 10
        (-18.0172, 0.61, 1.51742),
        (6.2876, 1.84, 1.84666),
        (25.143, d13, None),
        (INF, 0.5, None),
        (8.3102, 1.63, 1.56865),  # 15
        (-168.3031, d16, None),
        (8.7299, 1.06, 1.92286),
        (5.0, 2.7, 1.48749),
        (-58.7601, d19, None),
        (-247.8095, 1.26, 1.50842),  # 20
        (-40.2664, 8.15, None),
        (INF, 1.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7068429B1/embodiment-7")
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
print(json.dumps(out))
