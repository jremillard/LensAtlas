"""Zoom lens, 15 elements, 71.8 to 196.1 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d14, d22, d26
    1: (0.27, 31.96, 18.89, 16.16, 43.74, 52.4993),
    2: (39.9, 17.92, 2.44, 9.21, 50.69, 52.510307),
    3: (50.06, 4.96, 7.58, 7.43, 52.47, 52.521747),
}


def rows(d5, d10, d13, d14, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (131.5, 2.2, 1.80518),  # 1
        (77.96, 6.5, 1.618),
        (348.6, 0.1, None),
        (86.98, 5.0, 1.618),
        (951.8, d5, None),  # 5
        (279.54, 1.5, 1.6968),
        (38.6, 5.61, None),
        (-39.44, 1.5, 1.6935),
        (53.74, 3.4, 1.84666),
        (-493.02, d10, None),  # 10
        (107.84, 6.0, 1.788),
        (-22.83, 0.8, 1.85026),
        (-75.83, d13, None),
        (INF, d14, None),
        (-469.3, 2.8, 1.6968),  # 15
        (-74.68, 0.12, None),
        (34.84, 4.8, 1.6968),
        (-90.13, 1.5, 1.85026),
        (70.06, 0.9, None),
        (381.99, 1.0, 1.7725),  # 20
        (28.93, 3.0, 1.84666),
        (36.87, d22, None),
        (-45.55, 1.88, 1.6727),
        (-60.76, 0.19, None),
        (232.13, 4.71, 1.713),  # 25
        (-90.19, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4702567A/example-2")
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
