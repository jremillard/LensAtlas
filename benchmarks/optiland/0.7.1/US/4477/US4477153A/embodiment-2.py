"""Zoom lens, 11 elements, 20.5 to 34.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d22
    1: (25.13, 36.500005),
    2: (11.18, 43.424951),
    3: (1.61, 51.421239),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.38e-06, -2.93e-09, 4.37e-12, -9.41e-16),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (70.07, 2.1, 1.72342),  # 1
        (20.1, 8.89, None),
        (149.05, 3.78, 1.59551),
        (-105.86, 1.94, None),
        (-83.21, 1.94, 1.7725),  # 5
        (32.87, 5.9, None),
        (41.09, 3.55, 1.80518),
        (223.27, d8, None),
        (44.57, 5.85, 1.7725),
        (-358.59, 2.0, None),  # 10
        (57.24, 5.85, 1.8061),
        (-63.91, 2.88, None),
        (-27.34, 3.06, 1.84666),
        (591.72, 3.26, None),
        (707.2, 2.36, 1.618),  # 15
        (-47.11, 0.66, None),
        (-1883.81, 1.6, 1.834),
        (32.14, 1.38, None),
        (-657.36, 2.89, 1.497),
        (-26.0, 0.1, None),  # 20
        (234.25, 2.65, 1.48749),
        (-47.96, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4477153A/embodiment-2")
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
