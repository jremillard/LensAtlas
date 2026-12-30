"""Zoom lens, 11 elements, 5.921 to 58.019 mm, f/2.82 to 3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18, d20
    1: (0.87, 23.14, 5.03, 3.5, 4.95, 2.0),
    2: (12.13, 11.89, 1.09, 5.15, 7.23, 2.0),
    3: (21.81, 2.21, 0.75, 10.31, 2.42, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.594, 4.77645e-05, 1.03633e-06, -4.33729e-08),
    17: (0.0, -0.000185332, 1.6869e-06, 0.0),
    18: (43.051, -2.58445e-05, 1.24478e-06, 1.79724e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (51.231, 1.8, 1.84666),  # 1
        (28.759, 6.7, 1.497),
        (-360.75, 0.1, None),
        (25.924, 4.1, 1.72),
        (90.885, d5, None),  # 5
        (97.158, 1.1, 1.834),
        (8.088, 4.3, None),
        (-29.79, 0.85, 1.51823),
        (9.679, 3.2, 1.84666),
        (35.803, d10, None),  # 10
        (INF, d11, None),
        (13.254, 2.0, 1.8061),
        (-671.816, 1.0, None),
        (5.407, 2.4, 1.51633),
        (42.766, 0.8, 1.80518),  # 15
        (4.504, d16, None),
        (10.659, 2.7, 1.58913),
        (-35.937, d18, None),
        (INF, 3.03, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587281B2/embodiment-8")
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
