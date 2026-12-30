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
    1: (INF, 2.991, 21.473, 26.651, 11.902),
    2: (257.77, 13.545, 10.92, 14.791, 23.763),
    3: (162.95, 22.894, 1.571, 4.774, 33.78),
}


def rows(d6, d11, d12, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (122.257, 3.34, 1.60311),  # 1
        (-176.527, 0.1, None),
        (47.907, 1.52, 1.80518),
        (25.369, 0.86, None),
        (26.095, 6.44, 1.6779),  # 5
        (1030.958, d6, None),
        (-179.096, 1.2, 1.81554),
        (44.569, 2.33, None),
        (-4713.562, 1.2, 1.62041),
        (34.35, 3.3, 1.84666),  # 10
        (129.691, d11, None),
        (INF, d12, None),
        (-151.066, 3.0, 1.744),
        (-49.607, 0.1, None),
        (34.756, 7.2, 1.744),  # 15
        (-49.328, 0.1, None),
        (-47.984, 1.2, 1.6727),
        (27.217, d18, None),
        (-34.203, 1.2, 1.883),
        (-64.514, 0.15, None),  # 20
        (132.41, 6.26, 1.803),
        (-118.235, 57.250837, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6246833B1/example-7")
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
