"""Zoom lens, 4 elements, 36.19 to 68.04 mm, f/7.15 to 13.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (19.93, 5.217337),
    2: (8.54, 24.743103),
    3: (2.48, 44.269727),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.74e-05, -2.77e-07, 1.23e-09, -1.24e-11),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (37.03, 1.5, 1.58376),  # 1
        (19.33, 10.72, None),
        (50.21, 3.0, 1.48749),
        (-16.78, 4.69, None),
        (INF, d5, None),  # 5
        (-69.26, 3.0, 1.60311),
        (-24.34, 4.89, None),
        (-18.27, 2.0, 1.79952),
        (7480.58, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218478A/example-1")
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
