"""Zoom lens for a copying machine, 6 elements, 322.61 to 342.13 mm, f/11.2. Optiland 0.7.1.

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
    1: (6.402, 4.843, 4.843, 6.402, 755.7759),
    2: (5.19, 6.055, 6.055, 5.19, 638.4434),
    3: (5.568, 5.677, 5.677, 5.568, 572.418),
    4: (7.582, 3.663, 3.663, 7.582, 475.3557),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (99.693, 19.44, 1.65844),  # 1
        (139.426, 9.871, None),
        (-147.267, 4.366, 1.61659),
        (185.729, d4, None),
        (-7207.246, 7.563, 1.744),  # 5
        (-114.174, d6, None),
        (INF, d7, None),
        (114.174, 7.563, 1.744),
        (7207.246, d9, None),
        (-185.729, 4.366, 1.61659),  # 10
        (147.267, 9.871, None),
        (-139.426, 19.44, 1.65844),
        (-99.693, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4514049A/embodiment-2")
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
