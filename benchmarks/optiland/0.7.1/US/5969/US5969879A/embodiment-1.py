"""Zoom lens, 10 elements, 10.03 to 29.79 mm, f/2.77 to 2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (1.573, 15.183, 7.935, 5.784, 6.0),
    2: (10.41, 6.345, 6.078, 7.643, 6.0),
    3: (14.697, 2.058, 6.062, 7.668, 6.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-5.934884, -0.000114142, 2.99227e-07, 7.10609e-08, -1.53597e-09),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (63.16, 1.0, 1.847),  # 1
        (31.984, 5.18, 1.62),
        (-183.0, 0.1, None),
        (22.207, 3.5, 1.62),
        (49.495, d5, None),  # 5
        (144.0, 0.8, 1.757),
        (7.295, 3.53, None),
        (-36.452, 0.8, 1.487),
        (8.268, 2.8, 1.806),
        (38.807, d10, None),  # 10
        (INF, 1.0, None),
        (21.945, 2.0, 1.773),
        (-13.27, 0.77, None),
        (-10.427, 0.8, 1.717),
        (-57.458, d15, None),  # 15
        (29.22, 1.6, 1.847),
        (12.68, 2.8, 1.589),
        (-15.335, d18, None),
        (INF, 5.0, 1.517),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969879A/embodiment-1")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
