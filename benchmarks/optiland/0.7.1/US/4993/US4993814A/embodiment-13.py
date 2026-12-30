"""Zoom lens, 7 elements, 12.2 to 29.7 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.61  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (28.776, 0.01, 11.90238),
    2: (15.705, 3.721, 11.90255),
    3: (1.5, 13.54, 11.90176),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (27.577, 1.6, 1.713),  # 1
        (12.957, 4.1, None),
        (510.921, 1.6, 1.713),
        (20.693, 1.3, None),
        (17.231, 3.5, 1.683),  # 5
        (42.614, d6, None),
        (12.103, 4.1, 1.6975),
        (-38.773, 1.9, None),
        (-14.096, 3.1, 1.7569),
        (11.953, 1.1, None),  # 10
        (23.615, 3.6, 1.7725),
        (-14.777, 0.9, None),
        (INF, d13, None),
        (INF, 15.168, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-13")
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
