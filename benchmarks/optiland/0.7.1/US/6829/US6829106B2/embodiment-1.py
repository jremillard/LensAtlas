"""Zoom lens, 9 elements, 28.5 to 170.11 mm, f/5.6 to 13.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (2.4, 2.8, 12.24, 8.201875),
    2: (4.32, 2.8, 3.62, 46.766272),
    3: (16.36, 0.2, 4.07, 52.551705),
    4: (17.45, 0.2, 1.99, 86.154427),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 7.7348e-05, 3.9897e-07, -3.6166e-09),
    11: (0.0, 0.00010069, 9.2198e-07, -1.1116e-08),
    14: (0.0, -1.1027e-05, 2.1498e-06, 2.938e-09),
    15: (0.0, -7.9575e-05, 1.7994e-06, 4.2939e-09),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-26.203, 1.0, 1.84666),  # 1
        (-36.484, 0.1, None),
        (31.99, 3.0, 1.48749),
        (-49.626, d4, None),
        (-14.212, 1.0, 1.7725),  # 5
        (12.523, 0.21, None),
        (13.781, 2.16, 1.84666),
        (48.506, d8, None),
        (12.033, 1.0, 1.84666),
        (8.5, 3.28, 1.48749),  # 10
        (-35.964, 0.1, None),
        (24.204, 2.4, 1.48749),
        (-21.85, d13, None),
        (-104.12, 3.38, 1.58547),
        (-19.669, 2.88, None),  # 15
        (-9.498, 1.4, 1.72916),
        (347.877, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829106B2/embodiment-1")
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
print(json.dumps(out))
