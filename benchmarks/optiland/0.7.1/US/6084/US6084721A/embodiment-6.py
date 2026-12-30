"""Zoom lens, 24 elements, 9 to 378.65 mm, f/1.75 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 25
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d17, d24, d43
    1: (3.74, 2.14, 174.41, 3.3, 10.43924),
    2: (63.24, 57.99, 54.49, 7.86, 10.44112),
    3: (101.74, 65.64, 2.49, 13.72, 10.43906),
    4: (121.44, 19.22, 10.1, 32.83, 10.43303),
    5: (128.94, 2.13, 0.64, 51.87, 10.44476),
}


def rows(d8, d15, d17, d24, d43):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (322.408, 5.5, 1.76168),  # 1
        (180.274, 1.78, None),
        (178.335, 25.4, 1.43496),
        (-1047.89, 0.3, None),
        (211.704, 15.3, 1.43496),  # 5
        (2413.835, 0.3, None),
        (139.72, 14.28, 1.49845),
        (416.349, d8, None),
        (524.472, 2.0, 1.82017),
        (42.624, 7.6, None),  # 10
        (-80.7, 1.8, 1.77621),
        (72.517, 5.27, None),
        (-91.866, 1.8, 1.77621),
        (48.545, 5.93, 1.93306),
        (-467.03, d15, None),  # 15
        (-128.478, 3.65, 1.48915),
        (-90.194, d17, None),
        (121.226, 8.55, 1.49845),
        (-86.48, 0.3, None),
        (88.406, 2.5, 1.85501),  # 20
        (44.982, 10.31, 1.49845),
        (-230.602, 0.3, None),
        (57.568, 6.92, 1.48915),
        (285.771, d24, None),
        (INF, 2.24, None),  # 25
        (-115.381, 1.8, 1.79013),
        (25.736, 4.53, 1.81265),
        (94.728, 6.53, None),
        (-23.48, 1.6, 1.73234),
        (39.48, 9.56, 1.59911),  # 30
        (-24.387, 30.29, None),
        (-56.492, 5.2, 1.48915),
        (-28.055, 0.2, None),
        (-50.067, 2.2, 1.79013),
        (37.464, 7.34, 1.50349),  # 35
        (-56.934, 1.1, None),
        (85.675, 8.66, 1.55099),
        (-26.487, 2.2, 1.81265),
        (-80.383, 0.2, None),
        (60.92, 6.24, 1.51977),  # 40
        (-64.786, 5.0, None),
        (INF, 50.0, 1.51825),
        (INF, d43, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084721A/embodiment-6")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
