"""Zoom lens for a copying machine, 6 elements, 324.41 to 344.06 mm, f/11.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d6, d7, d9, d13
    1: (8.339, 6.911, 6.911, 8.339, 748.5048),
    2: (7.0, 8.25, 8.25, 7.0, 630.5109),
    3: (7.418, 7.832, 7.832, 7.418, 564.1141),
    4: (9.643, 5.607, 5.607, 9.643, 466.5219),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (105.528, 10.705, 1.60311),  # 1
        (166.711, 22.78, None),
        (-140.256, 3.461, 1.60342),
        (214.249, d4, None),
        (-843.0, 8.2, 1.785),  # 5
        (-114.097, d6, None),
        (INF, d7, None),
        (114.097, 8.2, 1.785),
        (843.0, d9, None),
        (-214.249, 3.461, 1.60342),  # 10
        (140.256, 22.78, None),
        (-166.711, 10.705, 1.60311),
        (-105.528, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4514049A/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
