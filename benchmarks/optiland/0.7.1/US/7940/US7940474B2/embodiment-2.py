"""Zoom lens, 7 elements, 5.04 to 19.26 mm, f/2.82 to 6.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (14.48, 4.52, 3.22, 0.399283),
    2: (5.67, 10.7, 2.51, 0.387238),
    3: (0.98, 20.42, 2.81, 0.332457),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00046668, 1.41568e-05, -2.15957e-07, 1.34781e-09),
    2: (-0.462184, -0.000788756, -1.55754e-05, 1.12464e-06, -4.19529e-08),
    6: (-1.0, 0.00030449, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (24.088, 1.1, 1.858),  # 1
        (4.286, 2.03, None),
        (8.416, 1.67, 1.92286),
        (17.647, d4, None),
        (INF, 0.0, None),  # 5
        (5.566, 1.38, 1.766),
        (58.838, 0.35, None),
        (6.236, 1.19, 1.51742),
        (34.448, 0.45, 1.92286),
        (4.092, 0.52, None),  # 10
        (71.173, 1.12, 1.80518),
        (-13.958, d12, None),
        (18.321, 1.57, 1.51678),
        (-43.056, d14, None),
        (INF, 0.3, 1.51678),  # 15
        (INF, 0.3, None),
        (INF, 0.5, 1.51678),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7940474B2/embodiment-2")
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
