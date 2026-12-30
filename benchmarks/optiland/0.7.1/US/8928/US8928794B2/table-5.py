"""Zoom lens, 8 elements, 2.48 to 7.5 mm, f/1.35 to 1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.12  # no value depends on it

POSITIONS = {  # d6, d7, d11, d14, d16, d18
    1: (24.75, 8.15, 0.6, 3.25, 2.79, 1.2465),
    2: (9.57, 5.54, 0.4, 3.55, 5.29, 1.24904),
    3: (3.04, 1.7, 0.98, 2.72, 9.39, 1.24533),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1.98534, -0.000131792, -3.36609e-07, -9.73949e-09),
}  # fmt: skip


def rows(d6, d7, d11, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (26.683, 1.5, 1.883),  # 1
        (9.075, 8.27, None),
        (-30.639, 0.85, 1.6779),
        (13.19, 1.0, None),
        (15.539, 2.74, 1.92286),  # 5
        (40.106, d6, None),
        (INF, d7, None),
        (23.673, 2.1, 1.6935),
        (43.821, 0.4, None),
        (15.18, 3.79, 1.59282),  # 10
        (-18.44, d11, None),
        (12.203, 3.2, 1.6968),
        (-19.139, 0.7, 1.72151),
        (6.799, d14, None),
        (13.812, 2.2, 1.59282),  # 15
        (-29.951, d16, None),
        (INF, 2.0, 1.52),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8928794B2/table-5")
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
