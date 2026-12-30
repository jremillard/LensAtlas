"""Zoom lens, 10 elements, 18.2 to 43.61 mm, f/3.15 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.91  # no value depends on it

POSITIONS = {  # d4, d9, d14, d18
    1: (13.81, 2.18, 5.43, 3.39),
    2: (4.32, 2.16, 6.18, 10.16),
    3: (1.21, 2.13, 5.92, 17.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.50813e-06, -3.45539e-09, 2.01386e-10, 3.32928e-13),
    5: (0.0, -3.93427e-05, 1.54149e-07, -2.9591e-09, -5.34047e-13),
    11: (0.0, -8.13275e-05, -1.47658e-07, -1.23034e-08, 3.30991e-10),
    16: (0.0, -2.82144e-05, -5.96018e-07, 1.03961e-08, -1.86056e-10),
}  # fmt: skip


def rows(d4, d9, d14, d18):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-104.055, 1.8, 1.7725),  # 1
        (14.434, 4.34, None),
        (22.517, 2.46, 2.0196),
        (37.699, d4, None),
        (19.542, 3.63, 1.59201),  # 5
        (-36.742, 0.1, None),
        (23.476, 1.93, 1.55332),
        (-69.168, 0.8, 1.84666),
        (108.759, d9, None),
        (INF, 2.0, None),  # 10
        (-30.284, 1.4, 1.73077),
        (14.52, 0.0, None),
        (14.622, 3.03, 1.55332),
        (-12.579, d14, None),
        (-28.953, 2.36, 1.80486),  # 15
        (-15.406, 3.46, None),
        (-9.066, 1.2, 1.804),
        (-96.285, d18, None),
        (-70.0, 3.2, 1.883),
        (-30.0, 0.1, None),  # 20
        (INF, 2.36, 1.5168),
        (INF, 1.1, None),
        (INF, 0.5, 1.5168),
        (INF, 0.48, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8547644B2/example-3")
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
