"""Zoom lens, 24 elements, 9 to 117 mm, f/1.7 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 22
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d18, d21, d42
    1: (0.88, 47.01, 5.4, 8.244675),
    2: (20.42, 24.56, 8.31, 8.240782),
    3: (33.62, 9.78, 9.88, 8.248934),
    4: (42.45, 3.3, 7.54, 8.239283),
    5: (46.47, 4.71, 2.1, 8.242299),
}


def rows(d10, d18, d21, d42):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (-899.355, 2.5, 1.76168),  # 1
        (110.946, 4.24, None),
        (179.567, 10.43, 1.43985),
        (-162.561, 6.98, None),
        (102.046, 2.0, 1.61673),  # 5
        (60.702, 0.02, None),
        (60.679, 16.09, 1.62032),
        (-228.657, 0.15, None),
        (54.929, 5.77, 1.73234),
        (105.402, d10, None),  # 10
        (53.206, 0.8, 1.88815),
        (21.213, 4.57, None),
        (-41.416, 0.8, 1.82017),
        (24.709, 3.23, None),
        (28.065, 0.8, 1.83945),  # 15
        (20.728, 5.0, 1.7626),
        (-45.999, 0.8, 1.88814),
        (103.594, d18, None),
        (-29.943, 0.9, 1.76077),
        (40.81, 2.36, 1.85501),  # 20
        (1201.272, d21, None),
        (INF, 1.1, None),
        (159.295, 3.33, 1.70558),
        (-60.368, 0.2, None),
        (119.213, 2.27, 1.50349),  # 25
        (-1478.014, 0.2, None),
        (74.499, 6.29, 1.50349),
        (-26.004, 1.3, 1.80811),
        (-114.378, 28.0, None),
        (72.105, 6.11, 1.48915),  # 30
        (-40.249, 0.2, None),
        (-92.459, 1.4, 1.83932),
        (46.43, 6.75, 1.50014),
        (-49.362, 0.2, None),
        (86.161, 6.49, 1.48915),  # 35
        (-26.372, 1.4, 1.83945),
        (-177.791, 0.2, None),
        (38.47, 4.22, 1.60548),
        (1675.041, 4.1, None),
        (INF, 30.0, 1.60718),  # 40
        (INF, 16.2, 1.51825),
        (INF, d42, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5737128A/example-1")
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
