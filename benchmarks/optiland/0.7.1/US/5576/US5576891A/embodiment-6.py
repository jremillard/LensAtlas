"""Zoom lens, 7 elements, 39.158 to 101.809 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.37, 7.224715),
    2: (7.81, 31.70685),
    3: (2.5, 71.22288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (20.0771, -2.23797e-05, 3.20285e-07, -1.12701e-08, 8.99475e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.867, 2.11, 1.56732),  # 1
        (42.334, 1.86, None),
        (-16.014, 1.5, 1.835),
        (16.154, 0.1, None),
        (15.971, 4.48, 1.58913),  # 5
        (-18.21, 0.82, None),
        (71.346, 3.2, 1.58313),
        (-18.922, 0.5, None),
        (INF, d9, None),
        (-54.159, 2.83, 1.70154),  # 10
        (-20.712, 2.64, None),
        (-18.964, 1.5, 1.7433),
        (-949.861, 3.68, None),
        (-16.853, 1.8, 1.5168),
        (-40.884, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-6")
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
