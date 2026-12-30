"""Zoom lens, 25 elements, 9 to 396 mm, f/1.75 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 28
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d17, d27, d46
    1: (2.2, 181.02, 3.3, 10.450822),
    2: (96.2, 68.99, 21.33, 10.450133),
    3: (127.42, 1.27, 57.83, 10.454272),
}


def rows(d10, d17, d27, d46):
    """Surfaces 1 to 46: radius, thickness, index."""
    return [
        (-12195.181, 5.5, 1.62409),  # 1
        (205.281, 1.42, None),
        (215.639, 21.06, 1.43496),
        (-761.401, 25.68, None),
        (303.002, 16.1, 1.43496),  # 5
        (-635.93, 0.3, None),
        (167.675, 16.11, 1.43496),
        (4194.02, 1.0, None),
        (133.825, 7.07, 1.43985),
        (206.204, d10, None),  # 10
        (-2292.006, 2.0, 1.82017),
        (42.438, 6.91, None),
        (-89.578, 1.8, 1.77621),
        (79.593, 3.72, None),
        (-91.851, 1.8, 1.77621),  # 15
        (46.032, 6.98, 1.93306),
        (-251.802, d17, None),
        (202.243, 8.74, 1.49845),
        (-121.699, 0.3, None),
        (120.712, 2.5, 1.85501),  # 20
        (66.746, 11.92, 1.48915),
        (-163.367, 0.2, None),
        (121.255, 10.94, 1.62032),
        (-96.607, 2.5, 1.85501),
        (-261.202, 0.2, None),  # 25
        (90.484, 7.52, 1.48915),
        (510.884, d27, None),
        (INF, 2.64, None),
        (-71.361, 1.8, 1.79013),
        (19.175, 5.77, 1.81265),  # 30
        (74.856, 6.0, None),
        (-29.479, 1.6, 1.73234),
        (32.711, 8.82, 1.59911),
        (-28.807, 24.0, None),
        (-153.141, 6.44, 1.48915),  # 35
        (-30.966, 0.2, None),
        (-54.491, 2.2, 1.79013),
        (41.225, 7.72, 1.50349),
        (-48.561, 1.1, None),
        (173.495, 7.17, 1.55099),  # 40
        (-27.83, 2.2, 1.81265),
        (-94.901, 0.2, None),
        (63.753, 5.89, 1.51977),
        (-62.214, 5.0, None),
        (INF, 50.0, 1.51825),  # 45
        (INF, d46, None),  # 46
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760967A/example-11")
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
