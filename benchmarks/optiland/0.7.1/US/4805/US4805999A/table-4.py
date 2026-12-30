"""Zoom lens for a copying machine, 8 elements, magnification 0.64 to 1.414, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d9, d15, d17
    1: (486.277, 8.413, 5.587, 3.683, 10.317, 295.8273),
    2: (465.779, 5.92, 8.08, 6.587, 7.413, 316.3701),
    3: (391.052, 2.5, 11.5, 11.5, 2.5, 391.052),
    4: (316.414, 7.413, 6.587, 8.08, 5.92, 465.6911),
}


def rows(d2, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (368.937, 3.5, 1.57501),  # 1
        (165.681, d2, None),
        (48.629, 10.0, 1.744),
        (179.999, 2.5, None),
        (187.562, 3.0, 1.62588),  # 5
        (37.475, 2.5, None),
        (62.204, 4.8, 1.67003),
        (123.945, d8, None),
        (INF, d9, None),
        (-123.945, 4.8, 1.67003),  # 10
        (-62.204, 2.5, None),
        (-37.475, 3.0, 1.62588),
        (-187.562, 2.5, None),
        (-179.999, 10.0, 1.744),
        (-48.629, d15, None),  # 15
        (-165.681, 3.5, 1.57501),
        (-368.937, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4805999A/table-4")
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
print(json.dumps(out))
