"""Camera lens, 11 elements, 100 mm, f/3.5. Optiland 0.7.1.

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
    1: (INF, 3.0, 23.696, 21.181, 6.14),
    2: (261.08, 14.072, 12.61, 9.706, 17.619),
    3: (164.28, 23.705, 3.0, 1.0, 26.321),
}


def rows(d6, d11, d12, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (110.81, 3.92, 1.64),  # 1
        (-199.157, 0.1, None),
        (41.882, 1.87, 1.80518),
        (24.928, 0.58, None),
        (25.365, 7.0, 1.6425),  # 5
        (324.383, d6, None),
        (-217.441, 1.2, 1.81554),
        (42.461, 1.26, None),
        (94.675, 1.2, 1.62041),
        (24.672, 3.85, 1.84666),  # 10
        (46.121, d11, None),
        (INF, d12, None),
        (-96.958, 3.0, 1.744),
        (-45.359, 0.1, None),
        (48.636, 6.28, 1.744),  # 15
        (-37.075, 0.1, None),
        (-36.187, 3.27, 1.6727),
        (35.195, d18, None),
        (-32.224, 4.05, 1.883),
        (-55.438, 0.15, None),  # 20
        (149.632, 3.78, 1.803),
        (-79.849, 65.308707, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246833B1/example-6")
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
