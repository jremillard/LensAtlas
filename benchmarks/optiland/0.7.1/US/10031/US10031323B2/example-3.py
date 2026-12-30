"""Zoom lens, 13 elements, 16.61 to 78.21 mm, f/2.07 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.83  # no value depends on it

POSITIONS = {  # d5, d11, d20, d23, d25
    1: (2.15, 22.55, 2.62, 7.41, 14.812097),
    2: (14.73, 7.13, 7.07, 4.14, 27.132525),
    3: (26.99, 1.16, 16.13, 1.96, 26.151358),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.646132, 2.37777e-05, 6.99525e-08, 1.7453e-10, 0.0),
    17: (1.62306, 7.24456e-05, 5.40826e-07, -1.74497e-09, 5.2814e-11),
    24: (0.0, -3.46423e-05, 3.25939e-08, -1.6235e-10, 5.24958e-13),
}  # fmt: skip


def rows(d5, d11, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (65.228, 2.0, 1.94595),  # 1
        (47.456, 5.17, 1.6968),
        (88.16, 0.15, None),
        (41.871, 4.94, 1.6968),
        (142.283, d5, None),  # 5
        (142.378, 1.2, 1.883),
        (13.179, 6.05, None),
        (-47.464, 0.9, 1.883),
        (35.446, 0.87, None),
        (28.835, 2.9, 1.94595),  # 10
        (1740.64, d11, None),
        (15.453, 5.04, 1.7725),
        (72.432, 2.84, None),
        (123.084, 2.65, 1.59282),
        (-45.869, 0.12, None),  # 15
        (-69.44, 0.7, 1.84666),
        (25.116, 0.07, None),
        (17.263, 3.62, 1.59282),
        (-87.337, 1.16, None),
        (INF, d20, None),  # 20
        (349.729, 0.7, 1.6935),
        (17.4, 2.27, 1.71736),
        (25.276, d23, None),
        (19.082, 4.93, 1.48749),
        (78.743, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10031323B2/example-3")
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
