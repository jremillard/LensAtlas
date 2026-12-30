"""Zoom lens, 24 elements, 8 to 160 mm, f/1.7 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 24
EPD = 0.4  # no value depends on it

POSITIONS = {  # d12, d20, d23, d44
    1: (0.52, 58.26, 6.0, 8.250944),
    2: (22.64, 32.92, 9.22, 8.256971),
    3: (43.59, 9.5, 11.7, 8.244054),
    4: (51.03, 5.75, 8.01, 8.240025),
    5: (54.34, 9.23, 1.21, 8.234928),
}


def rows(d12, d20, d23, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (-200.224, 2.7, 1.85649),  # 1
        (186.083, 6.51, None),
        (455.997, 12.01, 1.43985),
        (-127.284, 7.88, None),
        (142.838, 2.5, 1.79013),  # 5
        (99.498, 0.02, None),
        (98.215, 15.15, 1.43985),
        (-234.945, 0.2, None),
        (114.271, 10.09, 1.6052),
        (-511.37, 0.15, None),  # 10
        (59.804, 6.26, 1.6052),
        (114.982, d12, None),
        (47.01, 0.9, 1.88814),
        (16.663, 6.7, None),
        (-56.863, 0.8, 1.82017),  # 15
        (33.831, 4.47, None),
        (29.158, 5.32, 1.826),
        (-52.029, 0.9, None),
        (-31.823, 0.8, 1.75844),
        (72.877, d20, None),  # 20
        (-29.012, 0.75, 1.77621),
        (70.928, 1.24, 1.93301),
        (-370.095, d23, None),
        (INF, 1.3, None),
        (263.19, 4.11, 1.62287),  # 25
        (-54.541, 0.18, None),
        (156.992, 3.3, 1.50014),
        (-126.947, 0.15, None),
        (47.125, 7.68, 1.50349),
        (-40.483, 1.5, 1.83945),  # 30
        (-252.408, 28.0, None),
        (78.868, 5.51, 1.48915),
        (-41.808, 0.3, None),
        (-67.885, 1.4, 1.88814),
        (23.625, 7.81, 1.51825),  # 35
        (-67.344, 0.2, None),
        (51.956, 5.93, 1.51314),
        (-33.404, 1.3, 1.83945),
        (-888.472, 0.15, None),
        (35.701, 5.19, 1.51825),  # 40
        (-78.383, 4.5, None),
        (INF, 30.0, 1.60718),
        (INF, 16.2, 1.51825),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5737128A/example-3")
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
