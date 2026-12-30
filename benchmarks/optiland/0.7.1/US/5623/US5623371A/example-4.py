"""Camera lens, 9 elements, 51.25 mm, f/2.85. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d14
    1: (INF, 7.5599, 0.83),
    2: (83.692, 5.3326, 53.2742),
}


def rows(d8, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-46.5229, 1.7, 1.74077),  # 1
        (-92.1781, 0.14, None),
        (43.8548, 3.399, 1.83481),
        (-113.7258, 0.4, None),
        (24.1658, 2.694, 1.83481),  # 5
        (41.0233, 0.84, None),
        (94.3732, 1.15, 1.57501),
        (16.2732, d8, None),
        (INF, 4.385, None),
        (-13.3928, 1.45, 1.69895),  # 10
        (-517.0778, 4.094, 1.7725),
        (-18.2778, 0.298, None),
        (-102.601, 2.382, 1.83481),
        (-35.3916, d14, None),
        (-57.9973, 5.5, 1.58144),  # 15
        (-20.9649, 0.554, None),
        (-20.6841, 1.9, 1.834),
        (-35.4807, 38.500582, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5623371A/example-4")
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
print(json.dumps(out))
