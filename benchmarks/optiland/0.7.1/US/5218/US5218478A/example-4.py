"""Zoom lens, 4 elements, 39.3 to 67.7 mm, f/5.7 to 9.8. Optiland 0.7.1.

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

POSITIONS = {  # d7, d9
    1: (22.37, 8.827925),
    2: (17.12, 21.541217),
    3: (13.58, 36.31007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.88e-05, -1.38e-08, -5.05e-09, 3.38e-11),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (37.2, 1.5, 1.58306),  # 1
        (21.12, 9.37, None),
        (-659.33, 2.5, 1.497),
        (-19.37, 1.5, None),
        (INF, 4.0, None),  # 5
        (-51.76, 2.0, 1.51633),
        (-18.55, d7, None),
        (-21.58, 1.7, 1.7725),
        (-2190.87, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218478A/example-4")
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
