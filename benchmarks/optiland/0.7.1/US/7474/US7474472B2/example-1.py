"""Zoom lens, 7 elements, 7.98 to 22.98 mm, f/1.84 to 3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (17.81, 6.49, 2.51),
    2: (9.15, 11.36, 1.87),
    3: (1.3, 21.21, 1.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.857, 1.9117e-05, -7.9399e-07, 1.25291e-08, 0.0, 0.0),
    2: (-0.331, -4.8301e-05, -1.87391e-06, 9.14916e-08, -2.06253e-09, 1.96883e-11),
    6: (-0.325, -0.000108286, 5.17066e-07, -7.59167e-08, 3.18869e-09, 0.0),
    7: (-18.058, 7.08103e-05, 5.33584e-07, -6.05038e-08, 3.22384e-09, 0.0),
    12: (0.0, 0.000225205, 1.09111e-05, -1.45088e-06, 2.99941e-08, 0.0),
    13: (0.0, -0.000395988, 5.73474e-05, -4.14057e-06, 6.74351e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-20.591, 0.85, 1.7432),  # 1
        (11.203, 1.99, None),
        (22.665, 2.4, 2.0033),
        (-1878.73, d4, None),
        (INF, 0.0, None),  # 5
        (8.37, 2.8, 1.59201),
        (-38.98, 0.1, None),
        (9.076, 2.4, 1.883),
        (159.652, 0.5, 1.76182),
        (4.77, d10, None),  # 10
        (163.107, 2.3, 1.52542),
        (-13.302, d12, None),
        (47.335, 0.8, 1.52542),
        (157.532, 0.5, None),
        (INF, 0.74, 1.54771),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 1.0, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474472B2/example-1")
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
