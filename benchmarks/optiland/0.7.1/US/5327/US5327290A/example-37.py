"""Zoom lens, 4 elements, 39.3 to 77.6 mm, f/3.6 to 7.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (10.8, 11.638352),
    2: (4.935, 31.37967),
    3: (2.195, 49.566079),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.08448, -7.4248e-05, -4.777e-07, -1.1202e-08, 2.0401e-10, -3.8182e-12),
    4: (0.6521, 3.6959e-05, 3.6908e-07, 5.3794e-09, 2.5381e-11, -7.4858e-15),
    5: (-0.02221, 7.1668e-05, 2.8865e-08, 6.0884e-09, -6.4522e-11, 6.0779e-14),
    6: (-0.00798, 2.1076e-05, 7.3683e-08, 8.7149e-12, -9.5783e-13, -1.2345e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (20.501, 4.0, 1.84666),  # 1
        (13.309, 4.331, None),
        (49.305, 4.523, 1.5168),
        (-11.675, d4, None),
        (-28.492, 3.134, 1.5834),  # 5
        (-23.938, 5.963, None),
        (-11.057, 1.044, 1.7425),
        (-31.509, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-37")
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
