"""Telephoto lens, 8 elements, 174.05 to 200.19 mm, f/3.5. Optiland 0.7.1.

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
    1: (INF, 29.88, 8.68, 60.36414),
    2: (2047.4, 19.89, 18.67, 60.36439),
}


def rows(d5, d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (81.0, 8.0, 1.487),  # 1
        (-1999.8, 0.2, None),
        (70.0, 9.0, 1.487),
        (-473.01, 3.0, 1.728),
        (172.76, d5, None),  # 5
        (91.05, 7.0, 1.62),
        (-154.0, 2.5, 1.806),
        (373.2, d8, None),
        (INF, 2.0, None),
        (-400.0, 2.5, 1.72),  # 10
        (36.0, 2.67, None),
        (-1474.7, 2.0, 1.62),
        (15.18, 8.0, 1.624),
        (-93.0, 3.5, None),
        (INF, 16.215, 1.517),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4620774A/table-5")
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
