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
    1: (2.72, 181.02, 3.3, 10.44454),
    2: (96.72, 68.99, 21.33, 10.444604),
    3: (127.94, 1.27, 57.83, 10.445532),
}


def rows(d10, d17, d27, d46):
    """Surfaces 1 to 46: radius, thickness, index."""
    return [
        (-2535.35, 5.5, 1.62409),  # 1
        (220.34, 1.6, None),
        (234.37, 21.48, 1.43496),
        (-557.29, 20.21, None),
        (311.46, 15.02, 1.43496),  # 5
        (-615.77, 0.3, None),
        (160.85, 15.22, 1.43496),
        (2398.75, 1.0, None),
        (129.19, 6.55, 1.43985),
        (187.5, d10, None),  # 10
        (-2292.0, 2.0, 1.82017),
        (42.43, 6.91, None),
        (-89.57, 1.8, 1.77621),
        (79.59, 3.72, None),
        (-91.85, 1.8, 1.77621),  # 15
        (46.03, 6.98, 1.93306),
        (-251.8, d17, None),
        (202.24, 8.74, 1.49845),
        (-121.69, 0.3, None),
        (120.71, 2.5, 1.85501),  # 20
        (66.74, 11.92, 1.48915),
        (-163.36, 0.2, None),
        (121.25, 10.94, 1.62032),
        (-96.6, 2.5, 1.85501),
        (-261.2, 0.2, None),  # 25
        (90.48, 7.52, 1.48915),
        (510.88, d27, None),
        (INF, 2.64, None),
        (-71.36, 1.8, 1.79013),
        (19.17, 5.77, 1.81265),  # 30
        (74.85, 6.0, None),
        (-29.47, 1.6, 1.73234),
        (32.71, 8.82, 1.59911),
        (-28.8, 24.0, None),
        (-153.14, 6.44, 1.48915),  # 35
        (-30.96, 0.2, None),
        (-54.49, 2.2, 1.79013),
        (41.22, 7.72, 1.50349),
        (-48.56, 1.1, None),
        (173.49, 7.17, 1.55099),  # 40
        (-27.83, 2.2, 1.81265),
        (-94.9, 0.2, None),
        (63.75, 5.89, 1.51977),
        (-62.21, 5.0, None),
        (INF, 50.0, 1.51825),  # 45
        (INF, d46, None),  # 46
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760967A/example-3")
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
