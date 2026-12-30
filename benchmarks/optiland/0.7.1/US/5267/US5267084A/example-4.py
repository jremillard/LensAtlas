"""Zoom lens, 11 elements, 28.95 to 68.19 mm, f/3.6 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.0, 15.249, 6.64),
    2: (14.614, 7.588, 21.74),
    3: (24.952, 1.614, 42.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.2122e-05, 7.3888e-08, 4.4143e-10, 2.0132e-12),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-800.0, 2.3, 1.834),  # 1
        (32.873, 2.164, None),
        (36.376, 5.327, 1.51633),
        (7892.397, 0.2, None),
        (46.254, 5.68, 1.6223),  # 5
        (-97.767, d6, None),
        (-76.115, 1.3, 1.72916),
        (14.973, 3.315, None),
        (22.917, 3.6, 1.76182),
        (-58.481, 3.0, None),  # 10
        (INF, 6.608, None),
        (-26.43, 1.214, 1.78472),
        (22.375, 5.341, 1.58913),
        (-23.179, 0.2, None),
        (69.729, 6.291, 1.56873),  # 15
        (-19.592, d16, None),
        (-46.811, 3.5, 1.80518),
        (-27.29, 0.2, None),
        (-83.026, 1.88, 1.7725),
        (334.95, 6.427, None),  # 20
        (-19.299, 2.1, 1.72916),
        (-112.63, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5267084A/example-4")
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
