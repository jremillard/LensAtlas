"""Zoom lens, 14 elements, 1 to 99.73 mm, f/2.02 to 9.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d17, d20
    1: (0.55, 17.81, 1.59, 5.68),
    2: (13.82, 4.54, 5.61, 1.66),
    3: (17.13, 1.22, 0.6, 6.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.449444, -0.00130577, 0.000144949, -4.97456e-06, -1.43589e-09),
    14: (-1.90395, 0.000248662, 0.000152388, -5.95791e-06, 0.0),
    20: (-38.6255, 0.0130237, -0.00504705, 0.000941838, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (27.393, 0.58, 1.84666),  # 1
        (12.412, 2.07, 1.497),
        (-206.579, 0.08, None),
        (12.368, 1.32, 1.834),
        (33.551, d5, None),  # 5
        (9.736, 0.27, 1.883),
        (1.609, 0.8, None),
        (-4.555, 0.27, 1.883),
        (6.486, 0.08, None),
        (3.966, 1.02, 1.94595),  # 10
        (55.395, d11, None),
        (INF, 0.24, None),
        (8.135, 1.48, 1.58313),
        (-7.93, 0.09, None),
        (229.353, 1.28, 1.56384),  # 15
        (-3.943, 0.27, 1.92286),
        (-5.701, d17, None),
        (-4.33, 0.94, 1.6668),
        (-2.151, 0.38, 1.58313),
        (6.521, d20, None),  # 20
        (16.616, 0.54, 1.48749),
        (-14.713, 0.08, None),
        (4.594, 0.33, 1.84666),
        (2.564, 0.2, None),
        (3.604, 0.73, 1.6968),  # 25
        (-8.493, 1.1, None),
        (INF, 1.04, 1.51633),
        (INF, 1.02, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8248704B2/embodiment-4")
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
