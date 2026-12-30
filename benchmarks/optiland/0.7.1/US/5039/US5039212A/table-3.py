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

POSITIONS = {  # object distance, d2, d4, d6, d7, d9, d11, d13
    1: (303.52, 1.111, 15.072, 0.911, 0.911, 15.072, 1.111, 440.509),
    2: (372.93, 0.5, 15.683, 0.3, 0.3, 15.683, 0.5, 372.9301),
    3: (440.593, 1.111, 15.072, 0.911, 0.911, 15.072, 1.111, 303.478),
}


def rows(d2, d4, d6, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-56.917, 3.0, 1.56732),  # 1
        (17549.249, d2, None),
        (187.623, 13.105, 1.72),
        (-68.659, d4, None),
        (-44.472, 4.818, 1.76182),  # 5
        (-54.643, d6, None),
        (INF, d7, None),
        (54.643, 4.818, 1.76182),
        (44.472, d9, None),
        (68.659, 13.105, 1.72),  # 10
        (-187.623, d11, None),
        (-17549.249, 3.0, 1.56732),
        (56.917, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5039212A/table-3")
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
