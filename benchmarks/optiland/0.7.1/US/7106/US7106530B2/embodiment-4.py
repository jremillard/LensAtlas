"""Zoom lens, 21 elements, 8 to 160 mm, f/1.8 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 21
EPD = 0.4  # no value depends on it

POSITIONS = {  # d8, d17, d20, d41
    1: (0.8, 53.41, 4.5, 8.576083),
    2: (23.1, 27.52, 8.08, 8.573594),
    3: (41.56, 6.51, 10.63, 8.583245),
    4: (49.92, 3.44, 5.34, 8.58656),
    5: (51.77, 6.19, 0.74, 8.611861),
}


def rows(d8, d17, d20, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (-398.617, 2.0, 1.81265),  # 1
        (138.411, 5.88, None),
        (190.482, 11.07, 1.43985),
        (-158.221, 6.95, None),
        (104.571, 10.45, 1.62033),  # 5
        (-361.269, 0.2, None),
        (61.616, 8.76, 1.62033),
        (240.012, d8, None),
        (623.406, 0.8, 1.88815),
        (15.32, 5.99, None),  # 10
        (-120.427, 6.55, 1.81264),
        (-13.787, 0.8, 1.77621),
        (31.762, 0.2, None),
        (23.275, 4.97, 1.57047),
        (-66.697, 1.11, None),  # 15
        (-28.678, 0.8, 1.88815),
        (-58.591, d17, None),
        (-30.127, 0.8, 1.82017),
        (69.206, 2.34, 1.93306),
        (-290.396, d20, None),  # 20
        (INF, 1.3, None),
        (766.57, 4.1, 1.62286),
        (-42.08, 0.15, None),
        (148.919, 3.22, 1.52033),
        (-90.383, 0.15, None),  # 25
        (61.396, 6.6, 1.52033),
        (-35.78, 1.15, 1.79012),
        (698.727, 34.0, None),
        (79.382, 5.22, 1.51825),
        (-47.92, 2.24, None),  # 30
        (-86.685, 1.15, 1.80401),
        (25.952, 6.44, 1.52032),
        (-114.488, 0.15, None),
        (59.87, 6.98, 1.48915),
        (-27.698, 1.15, 1.81078),  # 35
        (-219.881, 0.15, None),
        (48.862, 5.74, 1.52032),
        (-55.798, 4.5, None),
        (INF, 30.0, 1.60718),
        (INF, 16.2, 1.51825),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106530B2/embodiment-4")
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
