"""Zoom lens, 10 elements, 0.95 to 1.35 mm, f/5.26 to 5.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.047  # no value depends on it

POSITIONS = {  # d8, d11, d15, d24
    1: (0.5, 0.35, 1.63, -0.079534),
    2: (0.5, 1.04, 0.93, -0.314601),
    3: (0.5, 1.81, 0.16, -0.733402),
    4: (0.35, 1.96, 0.16, -0.821837),
}


def rows(d8, d11, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.36, 1.883),  # 1
        (0.996, 0.82, None),
        (INF, 0.31, 1.514),
        (INF, 0.37, None),
        (-6.212, 0.6, 1.51742),  # 5
        (7.399, 0.24, None),
        (20.66, 1.09, 1.51633),
        (-1.988, d8, None),
        (5.439, 0.9, 1.7725),
        (-3.566, 0.31, 1.92286),  # 10
        (-8.344, d11, None),
        (12.0, 0.03, None),
        (INF, 0.28, 1.48749),
        (1.2, 0.32, 1.5927),
        (1.542, d15, None),  # 15
        (2.648, 1.45, 1.48749),
        (-11.997, 0.16, None),
        (2.523, 1.47, 1.48749),
        (-1.897, 0.4, 1.92286),
        (-4.42, 0.15, None),  # 20
        (INF, 0.4, 1.523),
        (INF, 0.5, None),
        (INF, 1.6, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9019621B2/data-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
