"""Zoom lens, 10 elements, 5.906 to 60.14 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d11, d15, d19
    1: (0.9, 23.06, 5.47, 4.46, 7.83),
    2: (12.88, 11.04, 2.54, 5.82, 9.4),
    3: (21.71, 2.3, 0.68, 14.69, 2.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.454, -0.000306324, -2.61787e-06, -1.65182e-07),
    13: (18.609, 0.000384567, -2.87601e-08, 1.93141e-07),
    18: (1.557, 0.000101895, 0.0, 0.0),
    19: (1.097, 0.000300733, 7.17409e-06, -1.31885e-07),
}  # fmt: skip


def rows(d5, d10, d11, d15, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (44.689, 1.42, 1.84666),  # 1
        (25.256, 5.47, 1.6516),
        (249.304, 0.09, None),
        (29.23, 3.19, 1.6968),
        (91.595, d5, None),  # 5
        (51.908, 0.95, 1.816),
        (7.663, 5.02, None),
        (-23.041, 0.73, 1.51742),
        (10.929, 2.74, 1.84666),
        (53.992, d10, None),  # 10
        (INF, d11, None),
        (8.014, 3.17, 1.6935),
        (-23.3, 0.1, None),
        (16.827, 0.77, 1.84666),
        (6.933, d15, None),  # 15
        (-7.127, 0.9, 1.80518),
        (-14.05, 0.1, None),
        (30.417, 2.76, 1.6935),
        (-10.866, d19, None),
        (INF, 3.5, 1.51633),  # 20
        (INF, 1.0, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587281B2/embodiment-7")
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
