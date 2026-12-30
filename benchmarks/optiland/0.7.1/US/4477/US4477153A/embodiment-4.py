"""Zoom lens, 11 elements, 20.5 to 34.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d22
    1: (22.22, 36.530466),
    2: (10.38, 43.14858),
    3: (1.12, 51.861385),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.19e-06, -1.23e-09, 1.87e-12, 1.66e-15),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (61.22, 2.1, 1.6968),  # 1
        (19.81, 9.03, None),
        (364.2, 3.49, 1.60311),
        (-102.73, 2.42, None),
        (-78.86, 2.42, 1.7725),  # 5
        (28.18, 4.99, None),
        (37.11, 3.62, 1.74),
        (645.86, d8, None),
        (49.21, 5.85, 1.7725),
        (-194.7, 2.0, None),  # 10
        (48.3, 5.85, 1.8061),
        (-50.01, 1.73, None),
        (-28.55, 3.56, 1.84666),
        (174.26, 1.32, None),
        (1143.68, 3.65, 1.51633),  # 15
        (-56.74, 1.42, None),
        (388.24, 1.7, 1.834),
        (31.03, 1.85, None),
        (-108.43, 2.44, 1.48749),
        (-23.81, 0.1, None),  # 20
        (270.05, 2.59, 1.48749),
        (-38.65, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4477153A/embodiment-4")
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
