"""Telephoto lens, 8 elements, 174.79 to 200.005 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d8, d16
    1: (INF, 26.24, 14.69, 62.94933),
    2: (2049.8, 16.3, 24.63, 62.94908),
}


def rows(d5, d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (96.536, 3.0, 1.755),  # 1
        (55.627, 9.3, 1.518),
        (-1716.968, 0.2, None),
        (61.093, 6.2, 1.518),
        (166.627, d5, None),  # 5
        (95.862, 5.7, 1.518),
        (-372.234, 2.5, 1.755),
        (459.365, d8, None),
        (INF, 1.3, None),
        (-1706.445, 2.5, 1.743),  # 10
        (34.251, 2.56, None),
        (-138.575, 2.0, 1.658),
        (15.561, 8.0, 1.667),
        (-62.828, 2.8, None),
        (INF, 20.0, 1.517),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4620774A/table-1")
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
out["m_near"] = magnification(lens)
print(json.dumps(out))
