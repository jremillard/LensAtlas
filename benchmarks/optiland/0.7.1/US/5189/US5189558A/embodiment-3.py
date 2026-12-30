"""Zoom lens, 10 elements, 6.49 to 48.9 mm, f/1.4 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19, d23
    1: (1.3, 15.095, 3.764, 6.264, 0.01002246),
    2: (9.552, 6.843, 2.5, 7.528, 0.01004303),
    3: (14.895, 1.5, 7.591, 2.437, 0.01008368),
}

ASPHERES = {  # surface: K, A4, A6
    18: (0.0, -0.00022999, -9.77968e-07),
}  # fmt: skip


def rows(d5, d10, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (49.28, 1.0, 1.80518),  # 1
        (23.1954, 5.2, 1.60311),
        (-104.9168, 0.15, None),
        (18.4142, 3.75, 1.60311),
        (58.6398, d5, None),  # 5
        (60.7724, 1.1026, 1.6968),
        (6.6301, 2.0, None),
        (-9.8199, 1.0, 1.6968),
        (11.1626, 2.4, 1.80518),
        (-73.944, d10, None),  # 10
        (INF, 1.5, None),
        (8.957, 4.2, 1.6968),
        (-97.9282, 0.899, None),
        (-18.4246, 1.2, 1.80518),
        (9.9456, 0.5, None),  # 15
        (16.4456, 2.4, 1.6968),
        (-31.7035, d17, None),
        (9.9286, 4.1, 1.56384),
        (-29.2366, d19, None),
        (INF, 5.1, 1.54771),  # 20
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-3")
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
