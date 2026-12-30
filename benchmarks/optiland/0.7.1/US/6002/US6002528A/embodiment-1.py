"""Zoom lens, 20 elements, 1 to 12.6 mm, f/1.85 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d17, d38
    1: (0.07, 4.85, 0.21, 0.58947),
    2: (3.1, 1.39, 0.64, 0.589662),
    3: (4.81, 0.16, 0.15, 0.600847),
}


def rows(d7, d14, d17, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (96.249, 0.23, 1.81265),  # 1
        (9.936, 1.19, 1.48915),
        (-29.034, 0.67, None),
        (12.061, 0.86, 1.62287),
        (-40.202, 0.02, None),  # 5
        (5.584, 0.68, 1.65425),
        (13.052, d7, None),
        (8.376, 0.11, 1.88814),
        (1.975, 0.42, None),
        (17.743, 0.08, 1.80811),  # 10
        (5.523, 0.46, None),
        (-1.944, 0.08, 1.77621),
        (4.995, 0.33, 1.93306),
        (-5.197, d14, None),
        (-2.759, 0.09, 1.77621),  # 15
        (3.082, 0.36, 1.81265),
        (-82.751, d17, None),
        (INF, 0.19, None),
        (23.259, 0.37, 1.72793),
        (-4.709, 0.02, None),  # 20
        (6.634, 0.37, 1.62032),
        (-10.879, 0.02, None),
        (4.794, 0.61, 1.48915),
        (-3.509, 0.17, 1.83932),
        (15.564, 1.58, None),  # 25
        (-105.908, 0.35, 1.50349),
        (-4.869, 0.02, None),
        (71.845, 0.15, 1.83832),
        (1.78, 0.78, 1.50349),
        (-7.213, 0.02, None),  # 30
        (5.514, 0.82, 1.51825),
        (-1.967, 0.15, 1.80811),
        (-29.013, 0.03, None),
        (9.06, 0.74, 1.50349),
        (-2.442, 0.53, None),  # 35
        (INF, 3.16, 1.60718),
        (INF, 1.71, 1.51825),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6002528A/embodiment-1")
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
