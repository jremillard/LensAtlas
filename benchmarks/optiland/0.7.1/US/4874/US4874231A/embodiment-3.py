"""Zoom lens, 22 elements, 12.7 to 70 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 26  # not given in the patent
EPD = 0.64  # no value depends on it

POSITIONS = {  # d13, d20, d23, d25
    1: (0.588, 71.666, 11.846, 9.302),
    2: (49.862, 8.299, 19.439, 15.802),
    3: (65.024, 6.185, 12.891, 9.302),
}


def rows(d13, d20, d23, d25):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (352.819, 3.4, 1.62287),  # 1
        (112.285, 20.0, None),
        (-259.369, 2.5, 1.62287),
        (147.129, 1.0, None),
        (127.563, 8.0, 1.86954),  # 5
        (221.257, 9.351, None),
        (342.701, 3.3, 1.86954),
        (110.315, 23.5, 1.49926),
        (-141.122, 0.2, None),
        (125.876, 13.7, 1.60548),  # 10
        (-406.401, 0.2, None),
        (78.871, 11.8, 1.49926),
        (268.252, d13, None),
        (108.635, 1.2, 1.61992),
        (23.195, 11.2, None),  # 15
        (-137.323, 1.2, 1.6254),
        (43.672, 1.6, None),
        (33.753, 16.7, 1.6553),
        (-26.661, 1.2, 1.748),
        (179.896, d20, None),  # 20
        (-44.766, 1.5, 1.72342),
        (250.0, 3.4, 1.81267),
        (-149.383, d23, None),
        (-93.667, 4.0, 1.76258),
        (-50.815, d25, None),  # 25
        (64.773, 10.0, 1.55098),
        (-40.425, 2.0, 1.80824),
        (-147.189, 10.0, None),
        (-56.0, 2.0, 1.67303),
        (145.269, 11.0, None),  # 30
        (211.361, 9.0, 1.51872),
        (-53.38, 0.2, None),
        (173.525, 7.0, 1.56606),
        (-122.09, 0.2, None),
        (155.69, 2.5, 1.79181),  # 35
        (38.224, 13.0, 1.49926),
        (-562.364, 0.2, None),
        (45.431, 7.5, 1.51872),
        (143.237, 5.0, None),
        (INF, 18.5, 1.51872),  # 40
        (INF, 50.5, 1.69978),
        (INF, 12.04, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4874231A/embodiment-3")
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
