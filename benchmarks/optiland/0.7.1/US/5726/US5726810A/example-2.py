"""Zoom lens, 5 elements, 31 to 57.9 mm, f/6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.8, 6.612, 8.81),
    2: (4.496, 4.914, 13.13),
    3: (5.746, 3.664, 17.29),
    4: (6.712, 2.699, 21.38),
    5: (7.51, 1.9, 25.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -8.573e-06, 7.7117e-07, -7.0218e-08, 2.9756e-09, -5.0403e-11, -2.724e-13, 1.9135e-14, -1.6964e-16),
    6: (0.0, 7.157e-05, 3.8906e-06, -4.44e-07, 4.7787e-08, -2.8556e-09, 9.5031e-11, -1.5807e-12, 9.7372e-15),
    9: (-1.001539, 2.5054e-05, -2.6217e-06, 1.543e-07, -4.8344e-09, 5.8777e-11, 3.5118e-13, -1.568e-14, 1.1055e-16),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (11.955, 3.9, 1.587),  # 1
        (-41.777, 0.95, 1.669),
        (23.258, 4.95, None),
        (INF, d4, None),
        (-6.7, 1.9, 1.595),  # 5
        (-7.769, 0.19, None),
        (37.692, 3.003, 1.51),
        (-13.4, d8, None),
        (-10.082, 1.2, 1.727),
        (-118.703, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5726810A/example-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
