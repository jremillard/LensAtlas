"""Zoom lens, 13 elements, 8.66 to 16.69 mm, f/4.07 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.43  # no value depends on it

POSITIONS = {  # d4, d10, d23
    1: (5.66, 20.77, 33.33196),
    2: (5.66, 10.0, 40.594674),
    3: (5.66, 2.2, 50.655337),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-22.229, 7.172e-06, -2.218e-09, 5.137e-12, 6.362e-16, -4.101e-18),
    2: (-1.514, 2.495e-08, -3.004e-13, -7.721e-10, 3.694e-12, -5.539e-15),
    3: (-2.521, -3.026e-05, 1.304e-07, 9.276e-11, -1.12e-12, 0.0),
    4: (72.86, 4.864e-05, 3.437e-07, 4.11e-21, 7.213e-12, 0.0),
    22: (-16.668, -9.744e-06, 1.934e-08, 4.733e-09, -3.792e-11, 0.0),
    23: (-0.461, 3.035e-06, -2.859e-08, -4.364e-10, 1.102e-11, 0.0),
}  # fmt: skip


def rows(d4, d10, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (325.73, 3.2, 1.583),  # 1
        (11.63, 10.9, None),
        (140.43, 2.8, 1.5254),
        (97.75, d4, None),
        (INF, 1.3, 1.618),  # 5
        (20.28, 3.4, None),
        (-70.55, 1.2, 1.618),
        (50.38, 0.2, None),
        (23.56, 3.6, 1.699),
        (-277.89, d10, None),  # 10
        (INF, 0.5, None),
        (16.68, 3.5, 1.6034),
        (-20.93, 1.2, 1.4875),
        (239.15, 0.4, None),
        (26.91, 2.7, 1.4875),  # 15
        (-19.28, 1.2, 1.883),
        (12.77, 3.4, 1.4875),
        (-32.9, 0.2, None),
        (53.8, 4.4, 1.4875),
        (-10.06, 1.0, 1.7859),  # 20
        (65.76, 0.4, None),
        (47.73, 6.9, 1.4964),
        (-11.64, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7738184B2/example-4")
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
