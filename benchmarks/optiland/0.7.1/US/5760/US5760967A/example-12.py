"""Zoom lens, 26 elements, 10 to 440 mm, f/1.75 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 28
EPD = 0.5  # no value depends on it

POSITIONS = {  # d10, d17, d27, d46
    1: (2.65, 178.58, 3.3, 10.43367),
    2: (92.65, 69.39, 22.49, 10.43208),
    3: (121.65, 2.62, 60.26, 10.4294),
}


def rows(d10, d17, d27, d46):
    """Surfaces 1 to 46: radius, thickness, index."""
    return [
        (379.828, 5.5, 1.74618),  # 1
        (186.863, 0.56, None),
        (184.777, 13.12, 1.43496),
        (582.434, 39.94, None),
        (320.718, 17.27, 1.43496),  # 5
        (-493.373, 0.3, None),
        (189.386, 14.52, 1.43496),
        (1332.151, 1.0, None),
        (121.356, 11.01, 1.49845),
        (194.765, d10, None),  # 10
        (20035.887, 2.0, 1.82017),
        (49.319, 5.33, None),
        (-151.124, 1.8, 1.77621),
        (60.835, 5.04, None),
        (-70.464, 1.8, 1.77621),  # 15
        (48.837, 6.55, 1.93306),
        (-375.689, d17, None),
        (282.657, 8.7, 1.49845),
        (-100.571, 0.3, None),
        (157.499, 2.5, 1.81265),  # 20
        (83.038, 11.25, 1.48915),
        (-152.19, 0.2, None),
        (139.976, 10.57, 1.62032),
        (-97.647, 2.5, 1.85501),
        (-253.501, 0.2, None),  # 25
        (91.15, 7.16, 1.48915),
        (500.08, d27, None),
        (INF, 4.07, None),
        (-55.871, 1.8, 1.79013),
        (25.902, 5.48, 1.81265),  # 30
        (132.845, 6.1, None),
        (-30.146, 1.6, 1.73234),
        (32.186, 10.57, 1.59911),
        (-27.399, 24.0, None),
        (-262.034, 6.95, 1.48915),  # 35
        (-31.464, 0.2, None),
        (-53.855, 2.2, 1.79013),
        (41.011, 7.81, 1.50349),
        (-52.466, 1.1, None),
        (128.364, 7.29, 1.55099),  # 40
        (-28.992, 2.2, 1.81265),
        (-121.651, 0.2, None),
        (73.014, 5.52, 1.51977),
        (-66.471, 5.0, None),
        (INF, 50.0, 1.51825),  # 45
        (INF, d46, None),  # 46
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760967A/example-12")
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
