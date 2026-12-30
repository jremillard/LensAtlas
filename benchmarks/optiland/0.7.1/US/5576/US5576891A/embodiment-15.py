"""Zoom lens, 7 elements, 39.097 to 101.568 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.62, 7.329651),
    2: (7.9, 32.210879),
    3: (2.5, 72.239259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.37089, -3.30665e-06, -8.86343e-08, 2.87098e-09, -2.5685e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (16.157, 2.04, 1.60342),  # 1
        (26.685, 2.28, None),
        (-16.39, 1.5, 1.883),
        (22.578, 4.71, 1.58913),
        (-20.297, 0.1, None),  # 5
        (40.826, 3.58, 1.58913),
        (-19.274, 0.5, None),
        (INF, d8, None),
        (-45.164, 2.91, 1.702),
        (-19.117, 2.55, None),  # 10
        (-17.7, 1.5, 1.7725),
        (-162.689, 3.62, None),
        (-16.374, 1.5, 1.48749),
        (-38.481, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-15")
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
