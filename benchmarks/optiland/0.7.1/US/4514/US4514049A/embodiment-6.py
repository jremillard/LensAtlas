"""Zoom lens for a copying machine, 6 elements, 324.29 to 343.94 mm, f/11.2. Optiland 0.7.1.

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
    1: (12.114, 6.516, 7.207, 11.423, 746.0986),
    2: (10.38, 8.25, 8.25, 10.38, 626.863),
    3: (11.678, 6.952, 8.676, 9.954, 563.7474),
    4: (14.503, 4.127, 6.88, 11.75, 467.9525),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (115.27, 10.908, 1.60311),  # 1
        (190.225, 23.213, None),
        (-140.585, 3.527, 1.61659),
        (241.266, d4, None),
        (-908.396, 7.771, 1.785),  # 5
        (-118.585, d6, None),
        (INF, d7, None),
        (118.585, 7.771, 1.785),
        (908.396, d9, None),
        (-241.266, 3.527, 1.61659),  # 10
        (140.585, 23.213, None),
        (-190.225, 10.908, 1.60311),
        (-115.27, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4514049A/embodiment-6")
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
