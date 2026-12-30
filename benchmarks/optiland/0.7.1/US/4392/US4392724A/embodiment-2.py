"""Telephoto lens, 9 elements, 105.187 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d11, d17
    1: (INF, 14.4023, 4.8129, 42.34549),
    2: (265.1865, 21.0977, 31.0537, 42.344652),
}


def rows(d6, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (107.669, 4.15, 1.76684),  # 1
        (-533.176, 0.7, None),
        (29.357, 6.7, 1.79668),
        (84.686, 2.05, None),
        (204.175, 3.3, 1.7552),  # 5
        (23.623, d6, None),
        (-82.105, 2.3, 1.7552),
        (26.484, 9.1, 1.76684),
        (-64.715, 3.0, None),
        (-7971.249, 4.3, 1.713),  # 10
        (-84.941, d11, None),
        (-822.692, 4.0, 1.59507),
        (-35.108, 2.0, None),
        (-32.776, 1.8, 1.79668),
        (51.278, 1.8, None),  # 15
        (43.213, 5.0, 1.59507),
        (168888.708, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4392724A/embodiment-2")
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
out["m_2"] = magnification(lens)
print(json.dumps(out))
