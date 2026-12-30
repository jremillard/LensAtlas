"""Zoom lens for near objects at a fixed distance, 19 elements, 14.822 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.74  # no value depends on it
DISTANCE = 692.709  # of the object

POSITIONS = {  # d7, d14, d19, d25, d34
    1: (0.217, 48.036, 0.682, 6.695, 40.455),
    2: (4.092, 42.185, 2.862, 6.492, 40.455),
    3: (9.879, 31.772, 8.939, 5.041, 40.455),
    4: (12.473, 26.755, 11.827, 4.576, 40.455),
    5: (16.532, 17.278, 19.067, 2.752, 40.455),
    6: (19.5, 9.038, 25.922, 1.171, 40.455),
}


def rows(d7, d14, d19, d25, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (80.51, 1.5, 1.80518),
        (38.0, 6.5, 1.65844),
        (1802.123, 0.2, None),  # 5
        (34.821, 4.5, 1.65844),
        (83.618, d7, None),
        (59.592, 1.2, 1.74443),
        (20.038, 5.0, None),
        (-115.363, 1.1, 1.744),  # 10
        (38.407, 0.2, None),
        (25.647, 4.4, 1.7552),
        (-200.0, 1.0, 1.74443),
        (27.251, d14, None),
        (82.598, 2.7, 1.49782),  # 15
        (-25.722, 1.0, 1.80518),
        (-41.18, 0.2, None),
        (31.84, 2.6, 1.49782),
        (-215.76, d19, None),
        (283.979, 2.4, 1.80518),  # 20
        (-20.0, 1.0, 1.62041),
        (30.863, 3.0, None),
        (-14.764, 1.0, 1.62374),
        (18.102, 2.5, 1.7552),
        (119.685, d25, None),  # 25
        (-39.262, 2.0, 1.79668),
        (-29.508, 0.2, None),
        (-79.596, 1.0, 1.80518),
        (26.918, 4.7, 1.49782),
        (-29.535, 0.2, None),  # 30
        (65.246, 3.3, 1.49782),
        (-56.668, 0.2, None),
        (52.11, 4.3, 1.49782),
        (-39.485, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["bf_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["bf_4"] = focus(lens)
out["magnification_4"] = magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["bf_5"] = focus(lens)
out["magnification_5"] = magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table, distance=DISTANCE)
out["bf_6"] = focus(lens)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
