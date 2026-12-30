"""Zoom lens, 16 elements, 10.29 to 23.39 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.51  # no value depends on it

POSITIONS = {  # d7, d14, d17, d26
    1: (22.0922, 0.9588, 10.8553, 38.912982),
    2: (11.2672, 7.5245, 5.8392, 46.249808),
    3: (4.7266, 14.2504, 0.8, 58.821136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-30.8682, 1.47706e-05, -2.6037e-08, 3.77473e-11, -3.00023e-14, 1.07463e-17),
    2: (-1.240297, 2.07897e-05, 2.98769e-08, 2.67684e-10, -1.63367e-12, 3.72598e-15),
    5: (2.187192, 3.13924e-05, -2.02309e-07, 1.58321e-09, -7.33956e-12, 1.39279e-14),
    24: (-0.780042, -9.42956e-06, 1.41825e-08, 2.44817e-11, 1.945e-13, 0.0),
}  # fmt: skip


def rows(d7, d14, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (98.2835, 3.0, 1.7433),  # 1
        (13.3, 17.0621, None),
        (-375.8017, 1.1, 1.83481),
        (26.2992, 0.25, 1.5146),
        (31.3128, 0.8586, None),  # 5
        (19.4744, 4.218, 1.69895),
        (44.8215, d7, None),
        (INF, 1.6811, None),
        (-69.6742, 2.4945, 1.68893),
        (-13.8558, 0.8, 1.883),  # 10
        (-37.5514, 0.15, None),
        (33.6029, 3.7863, 1.58913),
        (-14.1772, 0.8, 1.8061),
        (-28.4616, d14, None),
        (-31.0253, 0.8, 1.8042),  # 15
        (23.9527, 2.5703, 1.92286),
        (237.9034, d17, None),
        (41.0664, 4.5125, 1.497),
        (-35.8367, 0.15, None),
        (49.9837, 0.9, 1.90366),  # 20
        (17.1665, 11.7603, 1.497),
        (-14.5, 1.1, 1.90366),
        (-21.0822, 0.2, None),
        (-50.4122, 0.2, 1.5146),
        (-44.1195, 1.8, 1.834),  # 25
        (-53.8351, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8169718B2/embodiment-2")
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
