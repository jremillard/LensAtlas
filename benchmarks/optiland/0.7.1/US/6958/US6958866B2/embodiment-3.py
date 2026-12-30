"""Zoom lens, 9 elements, 38.74 to 195.45 mm, f/5.4 to 12.4. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d17
    1: (2.9, 17.34, 8.51),
    2: (17.16, 8.11, 44.7),
    3: (27.06, 3.88, 80.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 1.7094e-05, 9.2005e-07, 0.0),
    12: (0.0, -1.2206e-05, 3.0919e-07, 0.0),
    14: (0.0, -3.7649e-05, -1.8384e-06, 2.3338e-08),
    15: (0.0, -0.00012025, -1.7439e-06, 1.3862e-08),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-31.141, 1.5, 1.84666),  # 1
        (-41.48, 0.1, None),
        (29.647, 2.99, 1.497),
        (-123.071, d4, None),
        (-14.515, 1.1, 1.804),  # 5
        (11.241, 3.12, 1.84666),
        (-56.695, 0.1, None),
        (53.126, 0.8, 1.84666),
        (10.029, 3.91, 1.58913),
        (-19.842, 1.0, None),  # 10
        (72.378, 2.18, 1.58913),
        (-24.5, 1.0, None),
        (INF, d13, None),
        (-42.242, 2.38, 1.84666),
        (-22.223, 1.86, None),  # 15
        (-10.531, 2.0, 1.7725),
        (511.024, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6958866B2/embodiment-3")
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
