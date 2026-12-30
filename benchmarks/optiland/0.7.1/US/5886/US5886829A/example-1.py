"""Zoom lens, 5 elements, 30.9 to 72.82 mm, f/4.9 to 7.75. Optiland 0.7.1.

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
    1: (2.219, 7.494, 8.7),
    2: (4.221, 5.502, 13.74),
    3: (5.94, 3.773, 19.9),
    4: (7.432, 2.281, 27.44),
    5: (8.713, 1.0, 36.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    8: (-1.0739, 5.516e-05, 9.344e-06, -6.921e-07, 2.442e-08, -4.209e-10, 2.769e-12, 0.0, 0.0),
    9: (-0.2371, 0.0001618, 3.103e-06, -2.277e-07, 7.998e-09, -1.411e-10, 6.14e-13, 1.293e-14, -1.274e-16),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (10.9567, 3.26, 1.609),  # 1
        (-56.759, 1.0, 1.769),
        (19.8575, 4.0, None),
        (INF, d4, None),
        (-7.7185, 1.0, 1.498),  # 5
        (-12.6465, 0.25, None),
        (25.9235, 4.474, 1.502),
        (-10.179, d8, None),
        (-10.213, 1.7, 1.586),
        (207.317, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5886829A/example-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:3], first=1))
out["fg2"] = focal_length(build(table[4:8], first=5))
out["fg3"] = focal_length(build(table[8:10], first=9))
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
