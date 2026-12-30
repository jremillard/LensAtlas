"""Zoom lens, 13 elements, 1 to 17 mm, f/2.87 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d14, d21, d24, d26
    1: (0.17, 3.93, 1.42, 1.14, 1.44, 0.344619),
    2: (5.66, 0.42, 0.23, 2.16, 2.93, 0.340881),
    3: (6.57, 0.28, 0.23, 5.96, 0.54, 0.322461),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.128224, -0.0120097, 0.00231091, -0.00860297, 0.00531285),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (13.891, 0.33, 1.8061),  # 1
        (5.854, 1.03, 1.496999),
        (232.443, 0.03, None),
        (6.68, 0.76, 1.729157),
        (49.49, d5, None),  # 5
        (12.5, 0.18, 1.882997),
        (1.81, 0.44, None),
        (5.862, 0.15, 1.882997),
        (1.872, 0.59, None),
        (-4.349, 0.14, 1.8061),  # 10
        (51.393, 0.02, None),
        (4.005, 0.33, 1.92286),
        (-13.683, d13, None),
        (INF, d14, None),
        (1.874, 0.62, 1.583126),  # 15
        (144.162, 0.52, None),
        (9.133, 0.21, 1.595509),
        (2.049, 0.04, None),
        (3.024, 0.14, 2.0033),
        (1.319, 0.39, 1.712995),  # 20
        (-9.408, d21, None),
        (3.978, 0.41, 1.772499),
        (-4.003, 0.1, 1.834),
        (25.603, d24, None),
        (INF, 0.14, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7889437B2/example-4")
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
