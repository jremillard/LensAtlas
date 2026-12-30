"""Compact zoom lens for 35 mm film, f = 39 to 53 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d10
    1: (6.318, 1.539, 15.357, 10.333),
    2: (2.203, 1.539, 14.165, 20.033),
    3: (4.608, 1.539, 14.759, 14.022),
}


def rows(d2, d4, d8, d10):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-25.3, 1.3, 1.71615),  # 1
        (INF, d2, None),
        (-174.28, 2.6, 1.48914),
        (-21.22, d4, None),
        (14.62, 3.5, 1.6425),  # 5
        (-23.77, 1.0, 1.8393),
        (137.5, 3.06, None),
        (INF, d8, None),
        (-8.285, 1.6, 1.48914),
        (-13.377, d10, None),  # 10
        (INF, 6.9, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268792A/embodiment-13")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
