"""Zoom lens, 7 elements, 24.7 to 47 mm, f/4.08 to 7.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (13.2523, 6.387878),
    2: (7.3493, 19.778785),
    3: (3.7351, 35.379788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.439e-05, 1.04e-07, 1.11e-09, 1.862e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (21.435, 1.4, 1.6968),  # 1
        (8.392, 3.3, None),
        (11.239, 5.4, 1.57501),
        (-29.971, 0.7, None),
        (-14.229, 3.5, 1.79631),  # 5
        (11.077, 3.8, 1.5186),
        (-14.555, 0.2, None),
        (47.678, 2.8, 1.5186),
        (-13.366, d9, None),
        (-27.913, 2.6, 1.7424),  # 10
        (-19.186, 4.6, None),
        (-10.455, 1.3, 1.64),
        (-95.825, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-14")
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
