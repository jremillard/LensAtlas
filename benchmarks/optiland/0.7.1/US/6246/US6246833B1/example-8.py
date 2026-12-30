"""Camera lens, 11 elements, 100 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d12, d18
    1: (INF, 3.064, 25.414, 11.833, 6.446),
    2: (254.64, 14.972, 13.506, 8.728, 9.551),
    3: (156.94, 25.478, 3.0, 2.867, 15.411),
}


def rows(d6, d11, d12, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (98.669, 5.24, 1.61772),  # 1
        (-234.939, 1.05, None),
        (40.807, 1.49, 1.75084),
        (21.566, 0.14, None),
        (21.59, 7.18, 1.62041),  # 5
        (569.791, d6, None),
        (-176.203, 0.9, 1.717),
        (31.118, 1.27, None),
        (63.089, 0.9, 1.62041),
        (20.099, 3.15, 1.7552),  # 10
        (47.015, d11, None),
        (INF, d12, None),
        (-202.584, 3.01, 1.72),
        (-49.73, 0.15, None),
        (94.159, 4.0, 1.744),  # 15
        (-39.071, 0.48, None),
        (-35.386, 1.8, 1.65446),
        (44.497, d18, None),
        (-31.244, 4.66, 1.7552),
        (-59.26, 0.15, None),  # 20
        (586.94, 5.17, 1.744),
        (-44.721, 74.036252, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246833B1/example-8")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
