"""Zoom lens for a video camera, 8 elements, 9 to 54 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d7, d9, d16
    1: (3.001, 10.045, 25.288, 17.5607),
    2: (19.691, 12.39, 6.254, 17.5605),
    3: (29.019, 5.002, 4.313, 17.5607),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00019549, 2.6729e-06, -4.4438e-08),
    16: (0.0, 0.00029143, -1.6685e-06, 7.6109e-08),
}  # fmt: skip


def rows(d5, d7, d9, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (94.6412, 2.0, 1.80518),  # 1
        (38.445, 9.0001, 1.56965),
        (-116.1673, 0.1459, None),
        (26.3029, 4.0005, 1.6935),
        (47.5098, d5, None),  # 5
        (-24.6181, 0.6877, 1.883),
        (12.6521, d7, None),
        (-35.2648, 1.5019, 1.84666),
        (-20.6254, d9, None),
        (INF, 3.3014, None),  # 10
        (10.6915, 6.9998, 1.7495),
        (-54.3358, 0.2953, None),
        (-40.2653, 0.5002, 1.84666),
        (9.1909, 0.3188, None),
        (9.8937, 2.2, 1.60311),  # 15
        (-33.6823, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4995707A/embodiment-1")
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
