"""Zoom lens, 5 elements, 39 to 102 mm, f/4 to 10.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (14.6, 9.33761),
    2: (6.48, 34.68284),
    3: (2.056, 70.79434),
}

ASPHERES = {  # surface: K, A6, A8, A10
    1: (-4.758, -3.302e-06, -2.866e-09, -1.307e-10),
    2: (-0.5681, -1.997e-06, -1.194e-08, 8.592e-11),
    8: (-8.425, 6.561e-07, -1.741e-09, 1.857e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (16.802, 2.5, 1.58518),  # 1
        (14.513, 1.2, None),
        (-114.534, 1.8, 1.74),
        (60.723, 1.8, None),
        (43.568, 4.0, 1.5168),  # 5
        (-11.897, 1.4, None),
        (INF, d7, None),
        (-28.587, 2.5, 1.58518),
        (-18.823, 4.2, None),
        (-10.859, 1.5, 1.77279),  # 10
        (-35.639, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663837A/lens-table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
