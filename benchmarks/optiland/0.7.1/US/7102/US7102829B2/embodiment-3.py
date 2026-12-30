"""Zoom lens, 11 elements, 17.5 to 54 mm, f/3.6 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.87  # no value depends on it

POSITIONS = {  # d8, d14, d17, d21
    1: (32.55, 1.47, 8.49, 34.363832),
    2: (12.08, 4.38, 5.58, 46.569804),
    3: (2.63, 7.85, 2.11, 64.878125),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 4.24038e-05, 3.10416e-07, -3.53201e-09, 2.18966e-11, 2.40267e-15),
}  # fmt: skip


def rows(d8, d14, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (85.783, 3.6, 1.51633),  # 1
        (1466.008, 0.12, None),
        (63.138, 1.7, 1.622992),
        (13.852, 8.6, None),
        (-206.618, 1.3, 1.622992),  # 5
        (26.703, 0.12, None),
        (19.567, 3.1, 1.84666),
        (31.787, d8, None),
        (165.349, 1.8, 1.517417),
        (-32.899, 0.5, None),  # 10
        (INF, 2.5, None),
        (15.758, 0.7, 1.84666),
        (11.294, 3.96, 1.48749),
        (-64.716, d14, None),
        (-32.828, 0.8, 1.625882),  # 15
        (10.201, 2.75, 1.740769),
        (31.933, d17, None),
        (-30.844, 1.4, 1.58306),
        (-50.485, 0.21, None),
        (-107.67, 4.0, 1.51633),  # 20
        (-16.361, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7102829B2/embodiment-3")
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
