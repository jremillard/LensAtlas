"""Zoom lens, 8 elements, 24.7 to 48.5 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15, d16
    1: (18.3776, 0.318, 39.245),
    2: (7.6546, 4.418, 45.4448),
    3: (0.497, 8.418, 54.9444),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.245, 4.71396e-07, -7.8795e-08, 6.36924e-10, -3.04615e-12),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (44.902, 1.7, 1.64),  # 1
        (13.353, 7.0, None),
        (86.696, 1.6, 1.713),
        (28.24, 4.38, None),
        (24.798, 2.7, 1.80458),  # 5
        (44.272, d6, None),
        (42.509, 3.5, 1.66755),
        (-105.336, 2.8, None),
        (22.287, 5.0, 1.6968),
        (-58.354, 0.4, None),  # 10
        (-38.206, 6.5, 1.86074),
        (21.49, 0.82, None),
        (60.807, 1.0, 1.84042),
        (16.783, 5.0, 1.59507),
        (-20.535, d15, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329402A/embodiment-3")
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
