"""Zoom lens, 13 elements, 4.42 to 137.17 mm, f/3.5 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d24, d26
    1: (0.78, 32.34, 8.78, 2.45, 6.87, 7.63, 0.59261),
    2: (15.26, 13.95, 1.02, 9.31, 7.93, 9.66, 0.583588),
    3: (57.94, 0.88, 0.51, 12.99, 10.38, 6.16, 0.586306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0379335, -1.76663e-05, 3.61683e-06, 7.99749e-09, 2.62605e-10),
    14: (59.7919, 0.000173589, 6.21381e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (101.783, 1.3, 1.8061),  # 1
        (44.621, 4.67, 1.497),
        (-544.766, 0.18, None),
        (44.219, 3.51, 1.60311),
        (223.767, d5, None),  # 5
        (127.058, 0.7, 1.83481),
        (8.386, 4.85, None),
        (-31.378, 0.55, 1.7725),
        (26.058, 0.2, None),
        (16.617, 2.03, 1.92286),  # 10
        (81.57, d11, None),
        (INF, d12, None),
        (9.528, 3.15, 1.55332),
        (-102.098, 2.32, None),
        (26.481, 0.55, 1.64769),  # 15
        (9.087, 0.27, None),
        (12.849, 0.5, 1.84666),
        (9.843, 1.88, 1.51633),
        (-33.27, d19, None),
        (-46.713, 0.7, 1.48749),  # 20
        (14.596, d21, None),
        (16.706, 2.55, 1.83481),
        (-25.191, 0.15, 1.94595),
        (-91.271, d24, None),
        (INF, 0.6, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110275B2/example-7")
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
