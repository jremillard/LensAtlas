"""Zoom lens, 8 elements, 112.67 to 117 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d14
    1: (INF, 5.29, 18.3, 81.57743),
    2: (5946.88, 6.31, 17.28, 81.57742),
    3: (856.22, 12.99, 10.6, 81.57733),
}


def rows(d6, d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (132.332, 5.75, 1.72916),  # 1
        (-240.546, 1.01, None),
        (45.7, 9.2, 1.497),
        (-177.826, 0.23, None),
        (-159.988, 2.76, 1.64769),  # 5
        (108.068, d6, None),
        (-144.27, 4.0, 1.84666),
        (-62.674, 4.0, 1.54814),
        (38.175, d9, None),
        (-39.721, 1.5, 1.6727),  # 10
        (303.045, 5.91, 1.804),
        (-50.157, 0.2, None),
        (-366.502, 4.24, 1.804),
        (-72.903, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6532342B2/embodiment-1")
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
