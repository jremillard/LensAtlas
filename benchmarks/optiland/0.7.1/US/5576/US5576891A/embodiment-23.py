"""Zoom lens, 7 elements, 39.161 to 102.027 mm, f/4.6 to 9.1. Optiland 0.7.1.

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
    1: (15.51, 7.423192),
    2: (7.48, 30.41558),
    3: (2.5, 67.56539),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.3279, -3.19583e-06, -6.80721e-08, 4.78853e-09, -5.41071e-11),
    10: (-138.07521, 1.33881e-05, 2.41135e-07, -1.01457e-09, -5.46551e-11),
    11: (-0.28454, 3.90236e-06, 1.78823e-07, 8.07859e-10, -6.49043e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.871, 1.94, 1.58144),  # 1
        (46.71, 2.12, None),
        (-16.292, 1.5, 1.883),
        (20.761, 0.1, None),
        (19.169, 3.82, 1.58913),  # 5
        (-21.502, 0.46, None),
        (64.521, 3.46, 1.58313),
        (-17.07, 0.5, None),
        (INF, d9, None),
        (-182.11, 3.4, 1.70154),  # 10
        (-20.394, 1.56, None),
        (-17.163, 1.5, 1.7433),
        (845.824, 4.02, None),
        (-16.032, 1.8, 1.5168),
        (-62.87, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-23")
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
