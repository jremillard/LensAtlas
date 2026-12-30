"""Zoom lens, 24 elements, 10 to 440 mm, f/1.75 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 27
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d16, d26, d45
    1: (2.71, 109.52, 73.02, 3.3, 10.3894),
    2: (43.17, 82.36, 54.91, 8.11, 10.38702),
    3: (90.77, 45.78, 30.52, 21.48, 10.38305),
    4: (113.01, 8.72, 26.15, 40.67, 10.38961),
    5: (121.72, 2.87, 3.71, 60.26, 10.35239),
}


def rows(d8, d15, d16, d26, d45):
    """Surfaces 1 to 45: radius, thickness, index."""
    return [
        (376.21, 5.5, 1.72311),  # 1
        (177.11, 0.7, None),
        (176.93, 23.1, 1.43496),
        (-669.49, 0.3, None),
        (176.4, 18.9, 1.43496),  # 5
        (-2349.39, 0.3, None),
        (132.49, 11.53, 1.49845),
        (249.61, d8, None),
        (654.82, 2.0, 1.82017),
        (66.97, 3.79, None),  # 10
        (-2513.7, 1.8, 1.77621),
        (53.55, 6.67, None),
        (-64.98, 1.8, 1.82017),
        (45.67, 5.49, 1.93306),
        (353.68, d15, None),  # 15
        (INF, d16, None),
        (-1012.25, 6.0, 1.50014),
        (-101.88, 0.3, None),
        (198.87, 2.5, 1.65223),
        (78.98, 11.36, 1.59143),  # 20
        (-139.1, 0.2, None),
        (158.86, 9.85, 1.60548),
        (-94.56, 2.5, 1.85501),
        (-202.34, 0.2, None),
        (88.25, 6.31, 1.48915),  # 25
        (316.08, d26, None),
        (INF, 4.11, None),
        (-55.89, 1.8, 1.79013),
        (39.88, 4.44, 1.81265),
        (176.36, 5.84, None),  # 30
        (-34.79, 1.6, 1.73234),
        (33.38, 10.57, 1.59911),
        (-29.57, 24.0, None),
        (-652.77, 6.26, 1.48915),
        (-33.03, 0.2, None),  # 35
        (-56.24, 2.2, 1.79013),
        (36.97, 7.66, 1.50349),
        (-60.83, 1.1, None),
        (203.13, 7.32, 1.55099),
        (-29.08, 2.2, 1.81265),  # 40
        (-94.79, 0.2, None),
        (78.68, 6.15, 1.51977),
        (-61.86, 5.0, None),
        (INF, 50.0, 1.51825),
        (INF, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5790316A/example-2")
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
