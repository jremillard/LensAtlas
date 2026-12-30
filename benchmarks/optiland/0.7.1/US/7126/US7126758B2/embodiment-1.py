"""Zoom lens, 18 elements, 17.51 to 82.45 mm, f/3.6 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d14, d18, d21, d24, d26, d31
    1: (2.49, 15.14, 1.0, 1.5, 3.04, 12.33, 35.0),
    2: (13.68, 6.94, 3.2, 5.38, 3.04, 6.24, 43.27),
    3: (29.07, 1.22, 3.6, 9.23, 3.04, 2.0, 48.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.1164e-06, -4.9659e-08, 1.3037e-10, 0.0),
    28: (0.0, 4.6065e-06, 5.6601e-09, -1.5123e-11, 4.5847e-14),
}  # fmt: skip


def rows(d5, d14, d18, d21, d24, d26, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (119.374, 1.8, 1.84666),  # 1
        (49.289, 7.03, 1.72916),
        (530.863, 0.13, None),
        (44.189, 5.17, 1.7725),
        (123.773, d5, None),  # 5
        (92.506, 0.05, 1.52421),
        (81.956, 1.0, 1.83481),
        (10.675, 5.23, None),
        (-55.217, 1.0, 1.804),
        (29.689, 0.13, None),  # 10
        (17.287, 5.38, 1.6398),
        (-20.368, 0.28, None),
        (-18.241, 1.0, 1.60311),
        (162.287, d14, None),
        (INF, 0.25, None),  # 15
        (29.99, 1.0, 1.80518),
        (13.243, 3.48, 1.48749),
        (-51.074, d18, None),
        (35.922, 3.6, 1.59551),
        (-19.381, 1.0, 1.8044),  # 20
        (-26.457, d21, None),
        (-31.694, 2.53, 1.7847),
        (-13.486, 1.0, 1.65844),
        (251.469, d24, None),
        (-58.921, 1.0, 1.56384),  # 25
        (44.727, d26, None),
        (47.283, 9.13, 1.58313),
        (-25.454, 0.15, None),
        (50.278, 9.26, 1.497),
        (-20.241, 1.4, 1.84666),  # 30
        (-205.548, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126758B2/embodiment-1")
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
