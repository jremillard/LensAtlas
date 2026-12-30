"""Zoom lens, 6 elements, 5.13 to 30 mm, f/3.63 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (16.71, 3.94, 2.75),
    2: (3.16, 14.72, 2.32),
    3: (0.33, 26.96, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000140761, 6.45121e-06, -2.46671e-07, 3.4303e-09, -2.18708e-11),
    2: (-0.0135886, 0.000111873, 1.71606e-05, -6.23979e-07, 1.9695e-08, -3.80446e-10),
    5: (0.93572, -0.000755875, 3.49405e-05, -1.0202e-06, -8.70046e-08, 0.0),
    6: (-507.561, 0.000739165, 1.55692e-05, -1.22381e-06, 0.0, 0.0),
    7: (0.802453, -8.79521e-05, -5.20097e-05, -1.7697e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-94.563, 0.7, 1.84954),  # 1
        (7.54, 1.19, None),
        (8.586, 1.45, 2.00272),
        (13.178, d4, None),
        (6.302, 1.26, 1.6968),  # 5
        (-129.551, 0.1, None),
        (8.966, 1.95, 1.85135),
        (-5.729, 0.36, 1.69895),
        (3.847, 1.05, None),
        (INF, d10, None),  # 10
        (58.203, 1.5, 1.6968),
        (-17.689, d12, None),
        (INF, 0.8, 1.51633),
        (INF, 0.77, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8861093B2/example-3")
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
print(json.dumps(out))
