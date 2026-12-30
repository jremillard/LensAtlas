"""Camera lens, 11 elements, 45.003 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d18
    1: (INF, 9.847),
    2: (4493.69, 11.171),
    3: (1345.0, 14.235),
    4: (440.0, 22.939),
    5: (220.0, 35.128),
}


def rows(d18):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (55.2609, 6.668, 1.71615),  # 1
        (-270.1164, 0.45, None),
        (24.483, 4.203, 1.48915),
        (16.9214, 8.71, None),
        (-36.8548, 2.6, 1.67158),  # 5
        (30.3056, 2.727, None),
        (-146.8179, 6.0, 1.48915),
        (30.1775, 3.8, 1.85504),
        (INF, 4.959, None),
        (INF, 8.319, None),  # 10
        (-153.2146, 8.0, 1.48915),
        (-19.4714, 2.45, 1.63004),
        (-39.1233, 10.939, None),
        (-107.1179, 2.7, 1.80922),
        (52.5152, 5.799, 1.48915),  # 15
        (-52.5152, 5.31, None),
        (104.4296, 8.033, 1.49845),
        (-46.7552, d18, None),
        (70.4321, 4.499, 1.48915),
        (INF, 8.0, None),  # 20
        (INF, 19.0, 1.51825),
        (INF, 6.38, None),
        (INF, 50.0, 1.71615),
        (INF, 1.099769, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5936779A/embodiment-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
print(json.dumps(out))
