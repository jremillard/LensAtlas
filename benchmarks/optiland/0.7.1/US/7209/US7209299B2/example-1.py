"""Zoom lens, 16 elements, 24.72 to 116.5 mm, f/3.6 to 5.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d29
    1: (2.1726, 19.3969, 2.5585, 17.0465, 38.079004),
    2: (22.1435, 6.5646, 15.4829, 4.1222, 51.003147),
    3: (34.7219, 2.6583, 18.5624, 1.0426, 54.082006),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-6.6933, 4.704e-06, 2.1667e-09, -5.2564e-11, 1.048e-13),
}  # fmt: skip


def rows(d5, d14, d19, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (242.1205, 1.9, 1.84666),  # 1
        (64.7339, 7.3, 1.755),
        (-1831.6851, 0.1, None),
        (47.9741, 4.8, 1.816),
        (104.4072, d5, None),  # 5
        (78.9037, 0.2, 1.55389),
        (78.9037, 1.15, 1.83481),
        (13.0924, 6.6, None),
        (-48.8888, 0.9, 1.83481),
        (38.2686, 0.1, None),  # 10
        (25.4358, 5.3, 1.805182),
        (-27.7531, 0.16, None),
        (-25.7724, 0.9, 1.83481),
        (-9999.0, d14, None),
        (32.4485, 0.8, 1.805182),  # 15
        (18.3178, 4.6, 1.497),
        (-31.0784, 2.0, None),
        (27.6876, 2.2, 1.48749),
        (229.3722, d19, None),
        (-68.9111, 2.5, 1.84666),  # 20
        (-20.4254, 0.1, None),
        (-19.5549, 0.8, 1.83481),
        (98.5615, d23, None),
        (232.6091, 6.2, 1.497),
        (-24.6231, 0.1, None),  # 25
        (60.7408, 4.8, 1.48749),
        (-56.4358, 4.5552, None),
        (-23.4921, 1.1, 1.84666),
        (-71.5684, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209299B2/example-1")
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
