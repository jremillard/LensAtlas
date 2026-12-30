"""Zoom lens, 5 elements, 9 to 18 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d4, d5, d7, d11
    1: (30.698, 0.8, 6.415, 0.8, 14.803251),
    2: (13.683, 8.499, 4.602, 1.248, 16.168282),
    3: (2.576, 14.346, 2.522, 2.246, 17.24966),
}


def rows(d2, d4, d5, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (44.6155, 1.0, 1.6968),  # 1
        (13.8602, d2, None),
        (29.1628, 1.8046, 1.7495),
        (-269.295, d4, None),
        (INF, d5, None),  # 5
        (19.4465, 1.937, 1.7725),
        (-21.8407, d7, None),
        (-10.0631, 1.0, 1.7847),
        (19.8031, 0.9077, None),
        (94.3387, 2.1278, 1.7859),  # 10
        (-10.1085, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999007A/embodiment-12")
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
