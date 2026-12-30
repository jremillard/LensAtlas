"""Camera lens, 19 elements, 14.9 to 101.8 mm, f/2 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it
DISTANCE = 693.295  # of the object

POSITIONS = {  # d7, d14, d19, d25, d34
    1: (0.244, 43.831, 1.598, 10.295, 39.671),
    2: (3.118, 38.671, 4.685, 9.495, 39.671),
    3: (8.655, 28.133, 11.262, 7.919, 39.671),
    4: (10.766, 23.51, 14.727, 6.964, 39.671),
    5: (14.717, 13.925, 22.432, 4.894, 39.671),
    6: (17.07, 6.66, 30.152, 2.086, 39.671),
}


def rows(d7, d14, d19, d25, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (51.026, 1.5, 1.80518),
        (30.0, 8.0, 1.62374),
        (448.606, 0.2, None),  # 5
        (39.234, 4.0, 1.65128),
        (81.032, d7, None),
        (46.818, 1.2, 1.717),
        (18.714, 4.0, None),
        (226.333, 1.2, 1.76684),  # 10
        (54.379, 3.0, None),
        (-43.849, 2.8, 1.79668),
        (-25.0, 1.1, 1.6968),
        (-982.24, d14, None),
        (81.859, 2.7, 1.49782),  # 15
        (-26.5, 1.0, 1.80518),
        (-35.246, 0.2, None),
        (29.453, 2.0, 1.49782),
        (125.3891, d19, None),
        (-335.75, 2.0, 1.80518),  # 20
        (-20.0, 1.0, 1.62041),
        (48.402, 3.4, None),
        (-15.325, 1.0, 1.62041),
        (18.102, 2.5, 1.7552),
        (78.39, d25, None),  # 25
        (-38.823, 2.0, 1.76684),
        (-25.492, 0.2, None),
        (-75.372, 1.0, 1.80518),
        (24.759, 5.5, 1.49782),
        (-37.686, 0.2, None),  # 30
        (76.558, 3.8, 1.49782),
        (-58.196, 0.2, None),
        (40.937, 5.8, 1.49782),
        (-40.425, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-7")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["magnification_4"] = magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["magnification_5"] = magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
