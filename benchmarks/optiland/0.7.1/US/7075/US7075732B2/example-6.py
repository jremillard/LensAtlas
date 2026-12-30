"""Zoom lens, 7 elements, 7.952 to 27.27 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (22.28, 4.16, 5.64, 0.6087608),
    2: (9.82, 13.63, 4.0, 0.6234982),
    3: (2.2, 27.21, 2.8, 0.5612188),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.744, 1.01099e-11, 2.55746e-07, -4.50803e-09),
    6: (0.0, -1.07809e-05, -3.65463e-07, 0.0),
    7: (0.0, 5.59162e-05, -1.63843e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21714.389, 1.3, 1.8061),  # 1
        (8.162, 2.87, None),
        (14.791, 2.4, 1.84666),
        (50.672, d4, None),
        (INF, 0.8, None),  # 5
        (13.33, 1.9, 1.6935),
        (-272.159, 0.1, None),
        (7.488, 2.1, 1.618),
        (17.487, 2.27, 1.84666),
        (5.383, 1.5, None),  # 10
        (12241145.775, 1.15, 1.618),
        (-25.461, d12, None),
        (33.0, 2.0, 1.618),
        (-33.0, d14, None),
        (INF, 0.96, 1.54771),  # 15
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075732B2/example-6")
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
