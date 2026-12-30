"""Zoom lens, 16 elements, 7.6 to 111.49 mm, f/1.52 to 1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 16
EPD = 0.38  # no value depends on it

POSITIONS = {  # d7, d12, d15, d32
    1: (0.39, 52.91, 1.55, 8.002329),
    2: (33.92, 14.8, 6.13, 8.007649),
    3: (49.55, 3.78, 1.53, 7.990716),
}


def rows(d7, d12, d15, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (1169.481, 2.4, 1.81265),  # 1
        (98.429, 10.83, 1.51825),
        (-265.17, 0.2, None),
        (124.037, 8.29, 1.60548),
        (-281.395, 0.2, None),  # 5
        (51.797, 6.46, 1.64254),
        (97.915, d7, None),
        (71.045, 0.9, 1.82017),
        (17.601, 6.01, None),
        (-21.542, 0.9, 1.77621),  # 10
        (18.397, 4.63, 1.85501),
        (-4295.134, d12, None),
        (-27.245, 0.9, 1.79013),
        (31.613, 3.84, 1.85501),
        (1125.345, d15, None),  # 15
        (INF, 1.6, None),
        (INF, 4.73, 1.62286),
        (-30.301, 0.2, None),
        (-314.637, 6.99, 1.52033),
        (-19.154, 1.2, 1.83945),  # 20
        (-62.33, 0.2, None),
        (47.509, 5.72, 1.51976),
        (-83.974, 22.0, None),
        (95.84, 1.2, 1.85504),
        (32.514, 2.01, None),  # 25
        (78.907, 4.8, 1.48915),
        (-46.367, 0.2, None),
        (28.293, 5.65, 1.48915),
        (-133.007, 3.8, None),
        (INF, 29.0, 1.60718),  # 30
        (INF, 11.2, 1.51825),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6987622B2/table-6")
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
