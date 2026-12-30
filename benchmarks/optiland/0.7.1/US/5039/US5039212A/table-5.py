"""Zoom copying lens, 6 single lenses, 200 mm at 1 : 1, f/7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d7, d9, d13
    1: (318.461, 2.874, 0.3, 0.3, 2.874, 456.3362),
    2: (372.708, 4.92, 12.947, 12.947, 4.92, 372.7079),
    3: (456.42, 2.874, 0.3, 0.3, 2.874, 318.4191),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-55.21, 3.0, 1.56732),  # 1
        (-479.519, 0.5, None),
        (1185.32, 10.565, 1.72),
        (-55.428, d4, None),
        (-47.325, 8.069, 1.76182),  # 5
        (-61.267, d6, None),
        (INF, d7, None),
        (61.267, 8.069, 1.76182),
        (47.325, d9, None),
        (55.428, 10.565, 1.72),  # 10
        (-1185.32, 0.5, None),
        (479.519, 3.0, 1.56732),
        (55.21, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5039212A/table-5")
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
