"""Zoom lens, 16 elements, 33.616 to 64.078 mm, f/2. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7, d10, d21, d24
    1: (1.843, 25.904, 22.373, 3.279, 15.392),
    2: (21.484, 14.335, 12.132, 4.613, 16.227),
    3: (36.815, 4.011, 2.187, 5.808, 19.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -3.4517e-06, 6.1976e-12, -4.1754e-13, -6.977e-16),
    12: (0.0, 2.9317e-06, 1.0498e-09, 1.3788e-13, 0.0),
    27: (0.0, -9.6138e-07, 3.647e-08, -8.3787e-11, 6.8409e-14),
    28: (0.0, -6.8467e-06, 3.6554e-08, -8.8098e-11, 8.8328e-14),
}  # fmt: skip


def rows(d2, d7, d10, d21, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (123.032, 9.372, 1.62041),  # 1
        (-922.008, d2, None),
        (1397.732, 2.363, 1.59282),
        (32.317, 11.218, None),
        (-158.086, 1.983, 1.69895),  # 5
        (34.441, 6.41, 2.001),
        (131.774, d7, None),
        (391.87, 1.851, 1.48749),
        (50.53, 4.912, 1.84666),
        (297.321, d10, None),  # 10
        (174.448, 4.615, 1.58313),
        (-96.145, 3.414, None),
        (INF, 5.196, None),
        (-81.793, 1.838, 1.69895),
        (66.471, 10.111, 1.497),  # 15
        (-52.878, 0.197, None),
        (285.688, 6.044, 1.59282),
        (-77.204, 0.197, None),
        (85.075, 1.969, 1.6727),
        (33.037, 12.405, 1.59282),  # 20
        (-68.424, d21, None),
        (-3258.716, 4.067, 1.84666),
        (-43.747, 1.195, 1.71736),
        (24.924, d24, None),
        (60.427, 6.929, 2.001),  # 25
        (-56.938, 2.919, None),
        (-38.507, 1.969, 1.8061),
        (-656.496, 19.858, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11846764B2/example-2")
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
