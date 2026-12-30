"""Eyepiece of a camera viewfinder with eyesight correction, 61.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d1, d3, d5
    1: (22.4, 5.552, 0.948),
    2: (24.4, 3.442, 3.058),
    3: (27.0, 1.068, 5.432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.2592, -5.6323e-06, 1.7977e-08, 6.5009e-11, -2.3708e-13),
}  # fmt: skip


def rows(d1, d3, d5):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-18.9993, 7.9, 1.83481),
        (-33.6202, d3, None),
        (39.5164, 7.8, 1.52444),
        (-20.7635, d5, None),  # 5
        (-68.2266, 1.5, 1.80809),
        (261.0969, 0.8, None),
        (INF, 90.9857, 1.5168),
        (INF, 3.8078, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7102827B2/example-2")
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
