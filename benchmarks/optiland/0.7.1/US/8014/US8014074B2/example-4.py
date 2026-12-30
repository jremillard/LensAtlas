"""Viewfinder, 4 elements, 51.33 to 50.22 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.48, 2.32),
    2: (0.7, 4.1),
    3: (4.3, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.36836, -3.06435e-06, -2.36442e-07, 3.31369e-09, -1.11895e-11),
    8: (3.57007, -3.06375e-05, -4.74601e-07, 5.44906e-09, -2.15842e-11),
    10: (1.04379, -1.83099e-05, 1.89658e-07, -3.45695e-09, 5.85322e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 0.6, None),  # 1
        (INF, 1.0, 1.58306),
        (INF, 3.3, None),
        (INF, 81.44, 1.51633),
        (INF, 0.5, None),  # 5
        (-784.851, 1.89, 1.78472),
        (68.609, d7, None),
        (28.846, 5.0, 1.5247),
        (-35.502, d9, None),
        (19.087, 5.46, 1.5247),  # 10
        (-276.864, 2.34, None),
        (-52.358, 2.0, 1.57099),
        (15.896, 22.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8014074B2/example-4")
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
