"""Zoom lens, 7 elements, 39.131 to 101.809 mm, f/4.6 to 9.1. Optiland 0.7.1.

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
    1: (16.47, 7.172523),
    2: (7.85, 31.805339),
    3: (2.5, 71.581264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-11.998, -1.42448e-05, -3.64309e-08, -3.68864e-09, 1.53652e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (15.404, 2.06, 1.60342),  # 1
        (24.519, 2.26, None),
        (-16.526, 1.5, 1.883),
        (21.017, 0.13, None),
        (19.014, 4.84, 1.58913),  # 5
        (-18.425, 0.1, None),
        (49.279, 3.34, 1.58913),
        (-21.326, 0.5, None),
        (INF, d9, None),
        (-42.342, 2.83, 1.702),  # 10
        (-19.183, 2.74, None),
        (-17.728, 1.5, 1.7725),
        (-146.802, 3.62, None),
        (-16.287, 1.5, 1.48749),
        (-37.425, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-5")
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
