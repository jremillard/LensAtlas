"""Zoom lens for near objects at a fixed distance, 17 elements, 14.85 to 84.6 mm, f/2 to 3.3. Optiland 0.7.1.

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
DISTANCE = 692.544  # of the object

POSITIONS = {  # d7, d14, d19, d24, d31
    1: (0.184, 47.862, 0.965, 11.721, 38.789),
    2: (3.579, 42.357, 3.621, 11.157, 38.789),
    3: (9.671, 31.474, 9.729, 9.858, 38.789),
    4: (12.098, 26.549, 12.901, 9.184, 38.789),
    5: (16.413, 16.449, 20.249, 7.621, 38.789),
    6: (18.31, 11.323, 23.955, 7.145, 38.789),
}


def rows(d7, d14, d19, d24, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (90.091, 1.5, 1.80518),
        (37.0, 6.8, 1.6935),
        (546.28, 0.2, None),  # 5
        (34.551, 5.0, 1.67025),
        (92.696, d7, None),
        (42.215, 1.2, 1.7481),
        (17.151, 6.0, None),
        (-84.179, 1.1, 1.7481),  # 10
        (39.416, 0.2, None),
        (31.834, 5.0, 1.80518),
        (-60.0, 1.0, 1.77279),
        (39.749, d14, None),
        (54.499, 2.7, 1.49782),  # 15
        (-26.574, 1.0, 1.80518),
        (-42.259, 0.2, None),
        (32.989, 2.6, 1.49782),
        (420.82, d19, None),
        (-145.228, 2.4, 1.80518),  # 20
        (-18.5, 1.0, 1.6228),
        (55.24, 3.0, None),
        (-21.09, 1.0, 1.744),
        (182.353, d24, None),
        (-123.047, 5.5, 1.49782),  # 25
        (-13.3, 1.0, 1.80518),
        (-20.301, 0.2, None),
        (107.341, 3.5, 1.49782),
        (-47.37, 0.2, None),
        (38.216, 3.5, 1.49782),  # 30
        (-4596.038, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-12")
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
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_6"] = focus(lens)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
