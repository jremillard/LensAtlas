"""Zoom lens, 18 elements, 4.4 to 59.78 mm, f/1.66 to 2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d19, d35
    1: (0.78, 56.54, 2.05, 8.255684),
    2: (22.35, 27.94, 9.07, 8.25387),
    3: (31.21, 9.09, 19.06, 8.246652),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    31: (0.0, -2.0478e-06, 1.4135e-07, -2.1168e-10, 9.4777e-12),
}  # fmt: skip


def rows(d6, d13, d19, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (326.35, 1.8, 1.8466),  # 1
        (45.49, 4.18, None),
        (100.04, 6.53, 1.603),
        (-100.04, 0.1, None),
        (39.38, 7.19, 1.7725),  # 5
        (-556.54, d6, None),
        (68.04, 0.8, 1.8348),
        (15.6, 2.57, None),
        (-87.36, 0.8, 1.8348),
        (45.64, 2.01, None),  # 10
        (-20.62, 0.8, 1.8348),
        (11.38, 5.29, 1.80517),
        (-62.62, d13, None),
        (INF, 2.1, None),
        (-65.14, 6.97, 1.71299),  # 15
        (-13.16, 1.0, 1.8466),
        (-23.68, 0.1, None),
        (42.28, 2.85, 1.816),
        (-137.18, d19, None),
        (-33.25, 0.81, 1.804),  # 20
        (11.39, 5.64, 1.8466),
        (86.8, 8.73, None),
        (-70.53, 2.13, 1.8348),
        (70.53, 1.0, None),
        (23.85, 1.0, 1.8348),  # 25
        (12.97, 8.04, 1.56732),
        (-42.93, 0.5, None),
        (57.47, 1.0, 1.8466),
        (13.24, 6.05, 1.62041),
        (-58.24, 0.1, None),  # 30
        (136.88, 3.61, 1.497),
        (-26.32, 0.0, None),
        (INF, 21.0, 1.70154),
        (INF, 6.75, 1.51633),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985303B2/embodiment-6")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
