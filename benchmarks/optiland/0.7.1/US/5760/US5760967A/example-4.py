"""Zoom lens, 25 elements, 10 to 440 mm, f/1.75 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 28
EPD = 0.5  # no value depends on it

POSITIONS = {  # d10, d17, d27, d46
    1: (1.72, 178.58, 3.3, 10.421757),
    2: (91.72, 69.39, 22.49, 10.422767),
    3: (120.73, 2.62, 60.26, 10.398566),
}


def rows(d10, d17, d27, d46):
    """Surfaces 1 to 46: radius, thickness, index."""
    return [
        (335.04, 5.5, 1.74618),  # 1
        (176.61, 2.05, None),
        (176.88, 15.75, 1.43496),
        (803.17, 20.11, None),
        (390.22, 11.32, 1.43496),  # 5
        (-1444.28, 0.3, None),
        (193.35, 16.61, 1.43496),
        (-3277.13, 1.0, None),
        (137.02, 10.7, 1.49845),
        (265.11, d10, None),  # 10
        (20035.88, 2.0, 1.82017),
        (49.31, 5.33, None),
        (-151.12, 1.8, 1.77621),
        (60.83, 5.04, None),
        (-70.46, 1.8, 1.77621),  # 15
        (48.83, 6.55, 1.93306),
        (-375.68, d17, None),
        (282.65, 8.7, 1.49845),
        (-100.57, 0.3, None),
        (157.49, 2.5, 1.81265),  # 20
        (83.03, 11.25, 1.48915),
        (-152.19, 0.2, None),
        (139.97, 10.57, 1.62032),
        (-97.64, 2.5, 1.85501),
        (-253.5, 0.2, None),  # 25
        (91.15, 7.16, 1.48915),
        (500.08, d27, None),
        (INF, 4.07, None),
        (-55.87, 1.8, 1.79013),
        (25.9, 5.48, 1.81265),  # 30
        (132.84, 6.1, None),
        (-30.14, 1.6, 1.73234),
        (32.18, 10.57, 1.59911),
        (-27.39, 24.0, None),
        (-262.03, 6.95, 1.48915),  # 35
        (-31.46, 0.2, None),
        (-53.85, 2.2, 1.79013),
        (41.01, 7.81, 1.50349),
        (-52.46, 1.1, None),
        (128.36, 7.29, 1.55099),  # 40
        (-28.99, 2.2, 1.81265),
        (-121.65, 0.2, None),
        (73.01, 5.52, 1.51977),
        (-66.47, 5.0, None),
        (INF, 50.0, 1.51825),  # 45
        (INF, d46, None),  # 46
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760967A/example-4")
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
