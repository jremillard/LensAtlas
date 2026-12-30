"""Zoom lens, 11 elements, 18.2 to 37.73 mm, f/3.13 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.91  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (13.81, 1.93, 3.38),
    2: (3.99, 2.69, 10.14),
    3: (1.15, 2.45, 17.89),
    4: (7.62, 2.68, 5.64),
    5: (2.15, 2.66, 13.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.85163e-06, 2.51995e-08, -1.23319e-10, 5.11219e-13),
    5: (0.0, -3.51899e-05, -6.64966e-08, -2.63782e-09, 3.67039e-11),
    11: (0.0, -0.00013225, -3.53172e-07, -1.27746e-08, 3.31549e-10),
    18: (0.0, -2.39659e-05, -6.93775e-07, 1.20559e-08, -1.88442e-10),
}  # fmt: skip


def rows(d4, d14, d20):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (-94.621, 1.8, 1.7725),  # 1
        (15.06, 4.34, None),
        (21.162, 2.46, 2.0196),
        (33.575, d4, None),
        (19.374, 3.63, 1.59201),  # 5
        (-35.255, 0.1, None),
        (23.4, 1.93, 1.55332),
        (-58.814, 0.8, 1.80518),
        (97.707, 2.19, None),
        (INF, 2.0, None),  # 10
        (-29.238, 1.4, 1.73077),
        (14.838, 0.0, None),
        (14.532, 3.03, 1.55332),
        (-11.027, d14, None),
        (-62.514, 1.5, 1.51633),  # 15
        (299.115, 2.0, None),
        (-28.651, 2.36, 1.80518),
        (-14.939, 3.46, None),
        (-8.874, 1.2, 1.804),
        (-105.647, d20, None),  # 20
        (-200.0, 3.6, 1.883),
        (-28.459, 0.1, None),
        (INF, 2.36, 1.5168),
        (INF, 1.1, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, 0.47, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8547644B2/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
