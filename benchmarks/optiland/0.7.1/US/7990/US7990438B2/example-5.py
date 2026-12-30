"""Zoom lens, 7 elements, 8.04 to 23.24 mm, f/1.84 to 3.51. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12, d14
    1: (15.41, 4.35, 1.2, 2.8),
    2: (5.04, 7.69, 4.08, 1.05),
    3: (0.74, 18.75, 1.83, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.000169022, 3.81608e-06, -2.61953e-08, -2.43105e-12, 3.79084e-14),
    2: (-1.444, -0.000193476, 4.60911e-06, -4.34788e-08, 6.66389e-10, -8.53759e-12),
    6: (-0.075, -0.00020826, 1.8785e-06, -2.92497e-07, 1.16787e-08, 0.0),
    7: (0.0, 0.00011803, -9.91336e-08, -1.33341e-07, 1.03182e-08, 0.0),
    12: (0.0, -0.000102018, 6.11413e-06, -1.60498e-07, 3.08977e-10, 0.0),
    13: (0.0, 0.00134327, -2.38101e-05, 3.14569e-06, -8.47907e-08, 0.0),
    14: (0.0, 0.00289973, -0.000111093, 7.73839e-06, -1.66208e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-29.489, 0.85, 1.7725),  # 1
        (11.494, 0.87, None),
        (20.115, 2.0, 2.0033),
        (244.527, d4, None),
        (INF, 0.95, None),  # 5
        (8.02, 2.47, 1.58233),
        (-40.089, 0.15, None),
        (9.274, 2.8, 1.883),
        (-3028.174, 0.5, 1.78472),
        (4.809, d10, None),  # 10
        (22.283, 1.68, 1.7433),
        (-65.895, d12, None),
        (-24.255, 1.0, 1.52542),
        (-14.133, d14, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.44, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7990438B2/example-5")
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
