"""Zoom lens, 5 elements, 5.87 to 16.6 mm, f/2.92 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (13.72252, 8.37518, 0.370149),
    2: (6.6147, 10.63169, 0.370192),
    3: (0.51181, 16.11076, 0.37031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8234, 0.00042126, 1.2976e-06, 1.8897e-07, -2.8699e-09),
    6: (0.0, 0.0010178, 1.1119e-05, -9.6161e-06, 5.5973e-07),
    10: (11.2503, 0.0018022, 6.4467e-05, 3.2632e-05, 2.756e-08),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (37.0598, 1.0, 1.85135),  # 1
        (4.9359, 1.75, None),
        (7.8587, 1.6, 1.84666),
        (16.5416, d4, None),
        (4.6342, 1.9, 1.6935),  # 5
        (-6517.435, 0.55, None),
        (-70.0933, 1.1, 1.84666),
        (5.8445, 0.3182, None),
        (19.5418, 1.15, 1.7276),
        (-11.2979, d10, None),  # 10
        (INF, 0.6, 1.5168),
        (INF, 0.4, None),
        (INF, 0.5, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7667900B2/example-5")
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
