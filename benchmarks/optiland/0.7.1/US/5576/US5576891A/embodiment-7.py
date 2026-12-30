"""Zoom lens, 7 elements, 39.233 to 101.854 mm, f/4.6 to 9.2. Optiland 0.7.1.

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
    1: (16.79, 6.881994),
    2: (7.97, 32.208245),
    3: (2.5, 72.985743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.58925, -7.27682e-06, -4.56851e-08, -2.43385e-09, -1.69026e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (16.679, 2.02, 1.54814),  # 1
        (28.694, 1.58, None),
        (-15.302, 1.5, 1.883),
        (76.84, 0.14, None),
        (93.549, 4.43, 1.51823),  # 5
        (-15.572, 0.1, None),
        (32.101, 3.64, 1.48749),
        (-20.689, 0.5, None),
        (INF, d9, None),
        (-34.41, 2.95, 1.67003),  # 10
        (-17.687, 3.02, None),
        (-15.921, 1.5, 1.6968),
        (-129.918, 3.46, None),
        (-17.492, 1.8, 1.48749),
        (-36.622, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-7")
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
