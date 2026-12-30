"""Zoom lens, 19 elements, 14.85 to 99.643 mm, f/2.1 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.74  # no value depends on it
DISTANCE = 693.2  # of the object

POSITIONS = {  # d7, d14, d19, d25, d34
    1: (0.588, 44.655, 0.671, 7.824, 40.278),
    2: (4.399, 38.761, 2.996, 7.583, 40.278),
    3: (10.075, 28.267, 9.435, 5.961, 40.278),
    4: (12.85, 22.912, 12.284, 5.692, 40.278),
    5: (16.868, 13.146, 19.912, 3.811, 40.278),
    6: (19.223, 5.828, 27.65, 1.037, 40.278),
}


def rows(d7, d14, d19, d25, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (51.04, 1.8, 1.80518),
        (29.5, 7.0, 1.6172),
        (106.17, 0.2, None),  # 5
        (35.274, 4.8, 1.67003),
        (119.648, d7, None),
        (55.472, 1.3, 1.713),
        (17.262, 4.0, None),
        (51.736, 1.0, 1.77279),  # 10
        (24.872, 4.0, None),
        (-76.811, 1.0, 1.6516),
        (22.608, 4.0, 1.80384),
        (307.707, d14, None),
        (42.335, 3.1, 1.49782),  # 15
        (-26.0, 1.0, 1.80518),
        (-45.557, 0.2, None),
        (35.0, 2.0, 1.5168),
        (303.535, d19, None),
        (61.374, 2.2, 1.80518),  # 20
        (-38.0, 1.0, 1.62041),
        (19.0, 3.2, None),
        (-17.129, 1.0, 1.62041),
        (28.0, 2.3, 1.7552),
        (482.004, d25, None),  # 25
        (-42.161, 2.0, 1.79631),
        (-32.252, 0.2, None),
        (-89.023, 1.0, 1.80518),
        (27.675, 5.0, 1.49782),
        (-34.098, 0.2, None),  # 30
        (76.558, 3.2, 1.49782),
        (-57.382, 0.2, None),
        (37.279, 4.9, 1.49782),
        (-47.543, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-1")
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
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["m_4"] = abs(magnification(lens))
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["m_5"] = abs(magnification(lens))
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_6"] = abs(magnification(lens))
print(json.dumps(out))
