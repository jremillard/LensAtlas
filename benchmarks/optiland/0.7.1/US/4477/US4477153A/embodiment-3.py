"""Zoom lens, 11 elements, 20.5 to 34.48 mm. Optiland 0.7.1.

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
    1: (22.92, 36.425813),
    2: (10.32, 42.988441),
    3: (0.78, 51.34757),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.42e-06, -2.27e-09, 4.11e-12, -4.47e-16),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (65.3, 2.1, 1.6968),  # 1
        (19.79, 9.04, None),
        (217.5, 3.49, 1.60311),
        (-93.53, 2.17, None),
        (-70.55, 2.89, 1.7859),  # 5
        (31.34, 5.15, None),
        (40.34, 3.62, 1.80518),
        (400.48, d8, None),
        (45.58, 5.85, 1.7725),
        (-263.0, 2.0, None),  # 10
        (53.88, 5.85, 1.8061),
        (-55.05, 2.14, None),
        (-27.41, 3.61, 1.84666),
        (246.01, 1.32, None),
        (-1209.01, 3.65, 1.60311),  # 15
        (-49.48, 1.42, None),
        (436.16, 1.7, 1.834),
        (31.96, 1.63, None),
        (-146.93, 2.44, 1.48749),
        (-24.71, 0.1, None),  # 20
        (305.07, 2.69, 1.48749),
        (-39.35, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4477153A/embodiment-3")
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
