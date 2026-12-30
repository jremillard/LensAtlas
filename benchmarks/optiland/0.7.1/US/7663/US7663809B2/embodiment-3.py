"""Zoom lens, 6 elements, 7.71 to 22.2 mm, f/2.84 to 5.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.62, 6.2, 4.44, 0.937364),
    2: (5.5, 14.44, 2.63, 0.92734),
    3: (1.09, 21.49, 2.0, 0.934598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (140.8612, -3.26e-05, 2.7e-06, -4.97e-08, 3.22e-10),
    2: (-1.0, 0.000145, 4.9e-06, -3.68e-08, -1.46e-10),
    6: (-1.0, -0.000512, -8.53e-06, -3.48e-07, 0.0),
    12: (-8.4861, -5.41e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (147.423, 1.0, 1.8047),  # 1
        (6.739, 1.85, None),
        (10.59, 1.98, 1.84666),
        (28.703, d4, None),
        (INF, 0.34, None),  # 5
        (8.098, 2.23, 1.58332),
        (-20.059, 0.63, None),
        (13.715, 1.83, 1.883),
        (-5.961, 0.45, 1.68893),
        (4.556, d10, None),  # 10
        (30.569, 1.78, 1.694),
        (-31.572, d12, None),
        (INF, 0.8, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7663809B2/embodiment-3")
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
