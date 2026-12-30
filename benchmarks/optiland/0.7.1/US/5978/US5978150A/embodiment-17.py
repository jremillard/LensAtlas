"""Camera lens, 18 elements, 14.9 to 98.1 mm, f/2 to 4. Optiland 0.7.1.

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
DISTANCE = 693.451  # of the object

POSITIONS = {  # d7, d14, d19, d24, d33
    1: (1.089, 41.25, 1.129, 11.595, 39.72),
    2: (9.5, 25.551, 10.793, 9.219, 39.72),
    3: (11.611, 20.929, 14.258, 8.264, 39.72),
    4: (15.771, 10.971, 21.807, 6.512, 39.72),
    5: (16.638, 7.716, 26.386, 4.322, 39.72),
    6: (16.87, 5.549, 30.75, 1.893, 39.72),
}


def rows(d7, d14, d19, d24, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (52.027, 1.5, 1.80518),
        (30.5, 7.0, 1.6172),
        (131.933, 0.2, None),  # 5
        (33.143, 5.0, 1.62374),
        (94.758, d7, None),
        (38.096, 1.1, 1.713),
        (16.334, 4.151, None),
        (355.229, 1.1, 1.77279),  # 10
        (35.159, 3.2, None),
        (-51.546, 1.1, 1.744),
        (29.0, 4.7, 1.80384),
        (-99.982, d14, None),
        (59.846, 2.7, 1.49782),  # 15
        (-30.5, 1.0, 1.80518),
        (-44.528, 0.2, None),
        (30.3053, 2.7, 1.49782),
        (216.503, d19, None),
        (114.358, 2.4, 1.80518),  # 20
        (-18.0, 1.0, 1.6516),
        (25.297, 3.1, None),
        (-14.32, 1.0, 1.59319),
        (-367.727, d24, None),
        (-42.161, 2.0, 1.79668),  # 25
        (-30.296, 0.2, None),
        (-81.96, 1.2, 1.80518),
        (29.747, 5.8, 1.49782),
        (-33.739, 0.2, None),
        (76.558, 3.8, 1.49782),  # 30
        (-54.623, 0.2, None),
        (40.327, 5.2, 1.49782),
        (-51.417, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-17")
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
