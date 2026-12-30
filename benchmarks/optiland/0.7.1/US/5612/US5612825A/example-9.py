"""Zoom lens, 10 elements, 1 to 9.45 mm, f/1.67 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (0.13, 3.18, 1.54, 0.8820795),
    2: (1.08, 2.23, 1.16, 1.258443),
    3: (3.09, 0.22, 1.54, 0.8776119),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.288376, -0.0172687, 0.000396643, -0.000131636),
}  # fmt: skip


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (10.9079, 0.1538, 1.80518),  # 1
        (3.9954, 0.6923, 1.51633),
        (-8.953, 0.0308, None),
        (3.0909, 0.4154, 1.7432),
        (6.5289, d5, None),  # 5
        (2.6633, 0.0769, 1.883),
        (1.0506, 0.5449, None),
        (-1.2539, 0.0769, 1.60311),
        (1.5837, 0.2769, 1.84666),
        (44.1727, d10, None),  # 10
        (INF, 0.18, None),
        (2.5707, 0.5385, 1.58313),
        (-7.1394, d13, None),
        (3.9879, 0.1077, 1.84666),
        (1.5878, 0.5385, 1.48749),  # 15
        (-6.0985, 0.0231, None),
        (3.9615, 0.3077, 1.48749),
        (-5.7702, 0.7692, None),
        (INF, 0.7692, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5612825A/example-9")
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
