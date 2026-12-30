"""Zoom lens, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d20
    1: (0.17, 2.46, 0.75, 0.17, 0.7850938),
    2: (1.59, 1.04, 0.36, 0.56, 0.7826354),
    3: (2.53, 0.1, 0.75, 0.17, 0.7965478),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-2.31116, 0.0483193, -0.00474943, 0.0),
    16: (-30.7809, 0.047765, -0.00749379, 0.0),
    18: (-64.16, 0.25934, -0.245854, 0.0299765),
}  # fmt: skip


def rows(d5, d10, d13, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (11.494, 0.17, 1.846659),  # 1
        (3.664, 1.05, 1.696797),
        (-19.061, 0.04, None),
        (3.067, 0.53, 1.804),
        (7.666, d5, None),  # 5
        (6.899, 0.12, 1.882997),
        (0.916, 0.48, None),
        (-1.179, 0.12, 1.603112),
        (1.469, 0.42, 1.846659),
        (-18.57, d10, None),  # 10
        (1.443, 0.54, 1.583126),
        (14.48, 0.17, None),
        (INF, d13, None),
        (1.605, 0.12, 1.922862),
        (0.906, 0.77, 1.6691),  # 15
        (-3.936, d16, None),
        (-9.235, 0.12, 1.6691),
        (2.7, 0.18, None),
        (INF, 0.85, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5818646A/embodiment-2")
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
