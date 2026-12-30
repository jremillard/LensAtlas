"""Zoom lens, 8 elements, 38.9 to 131.001 mm, f/4.84 to 12.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d16
    1: (2.0, 0.6, 9.04323, 7.257113),
    2: (6.01171, 1.02474, 4.57222, 23.15877),
    3: (9.49632, 1.39939, 0.95, 56.071113),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.9054e-06, -7.8075e-08, 4.0479e-09, -2.5101e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 7.6068e-05, 1.4543e-07, -1.3692e-07, 4.8791e-09),
    11: (0.0, 0.00018989, -1.7894e-06, 8.8543e-08, -9.3587e-10),
    15: (0.0, 1.5988e-06, 8.3859e-07, -9.6874e-09, 1.1964e-10),
}  # fmt: skip


def rows(d4, d7, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (11.2486, 2.5, 1.51633),  # 1
        (-47.0932, 0.1, None),
        (-49.756, 1.0, 1.8061),
        (49.0566, d4, None),
        (-21.6874, 1.1168, 1.788),  # 5
        (-38.6082, 0.8149, None),
        (INF, d7, None),
        (21.642, 3.1231, 1.7725),
        (10.3018, 3.4298, 1.51633),
        (-16.0625, d10, None),  # 10
        (-8.3804, 0.85, 1.788),
        (-21.7095, 0.11, None),
        (-23.7221, 3.25, 1.84666),
        (-13.9829, 0.9255, None),
        (-11.4447, 1.0, 1.741),  # 15
        (-32.3585, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-22")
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
