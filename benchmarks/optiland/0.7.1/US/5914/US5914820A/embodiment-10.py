"""Zoom lens, 13 elements, 72.4 to 48.3 mm, f/3.08 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d17, d27
    1: (3.0, 29.014, 8.0, 17.981334),
    2: (14.138, 13.668, 17.0, 17.981714),
    3: (27.401, 1.5, 20.0, 17.981734),
}


def rows(d6, d11, d17, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (67.229, 3.8, 1.67),  # 1
        (32.831, 11.3, None),
        (136.958, 3.2, 1.62041),
        (55.928, 0.1, None),
        (37.783, 6.0, 1.70055),  # 5
        (54.629, d6, None),
        (50.009, 2.1, 1.54072),
        (38.289, 4.0, None),
        (52.228, 8.0, 1.67),
        (-44.828, 2.0, 1.80518),  # 10
        (-84.69, d11, None),
        (70.349, 8.5, 1.80518),
        (-70.474, 1.0, None),
        (-59.794, 2.4, 1.6398),
        (65.314, 6.5, None),  # 15
        (-82.655, 2.4, 1.80518),
        (108.628, d17, None),
        (-86.86, 3.2, 1.80518),
        (193.127, 2.0, None),
        (1109.632, 11.5, 1.62041),  # 20
        (-46.724, 0.1, None),
        (126.117, 8.5, 1.62041),
        (-176.025, 0.1, None),
        (75.118, 8.5, 1.62041),
        (571.811, 5.0, None),  # 25
        (INF, 41.2, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-10")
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
