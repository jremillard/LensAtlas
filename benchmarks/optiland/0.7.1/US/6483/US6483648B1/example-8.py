"""Zoom lens, 13 elements, 14.779 to 147.778 mm, f/3.63 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.74  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d24
    1: (1.2, 23.4, 5.051, 18.868, 32.000002),
    2: (21.675, 8.285, 12.705, 12.942, 45.24126),
    3: (35.0, 1.122, 38.777, 1.9, 43.580115),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.4207e-05, 4.9259e-09, 1.6629e-10, 0.0),
    8: (0.0, -1.6351e-05, -6.4256e-08, -1.4843e-09, 1.3925e-11),
    15: (0.0, -2.9609e-05, -3.5786e-08, 2.9034e-10, -2.7109e-12),
    23: (0.0, -5.7466e-06, -7.3847e-09, -1.4914e-10, -7.3752e-14),
    24: (0.0, 1.0931e-05, -4.7066e-09, -1.8045e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (93.344, 1.5, 1.84666),  # 1
        (46.744, 7.922, 1.60311),
        (-524.234, 0.1, None),
        (39.015, 6.758, 1.497),
        (149.122, d5, None),  # 5
        (255.748, 0.85, 1.7725),
        (15.824, 5.378, None),
        (-31.116, 0.85, 1.801),
        (30.906, 0.1, None),
        (29.966, 4.7, 1.84666),  # 10
        (-20.823, 0.299, None),
        (-18.374, 0.8, 1.741),
        (92.055, d13, None),
        (INF, 0.85, None),
        (20.681, 3.712, 1.48749),  # 15
        (-25.987, d16, None),
        (-34.514, 0.8, 1.84666),
        (-52.76, 0.8, 1.6968),
        (243.654, d19, None),
        (29.515, 6.403, 1.497),  # 20
        (-36.176, 0.7, 1.80518),
        (-224.727, 0.1, None),
        (64.418, 3.306, 1.60311),
        (-58.349, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-8")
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
