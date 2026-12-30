"""Zoom lens, 15 elements, 8.62 to 67.1 mm, f/1.23 to 1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (1.0, 24.497, 6.291, 8.612771),
    2: (19.038, 5.173, 7.577, 8.611675),
    3: (26.288, 3.5, 2.0, 8.609255),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (94.387, 1.9, 1.80518),  # 1
        (39.688, 8.9, 1.5168),
        (-133.487, 0.1, None),
        (35.911, 6.2, 1.713),
        (165.613, d5, None),  # 5
        (198.986, 0.9, 1.7725),
        (14.756, 3.7, None),
        (-22.942, 0.9, 1.713),
        (14.799, 3.5, 1.80518),
        (1145.304, d10, None),  # 10
        (-19.862, 0.9, 1.805),
        (-125.775, d12, None),
        (-107.517, 3.1, 1.713),
        (-26.741, 0.1, None),
        (42.021, 3.3, 1.713),  # 15
        (-300.84, 2.5, None),
        (INF, 6.5, None),
        (32.312, 4.2, 1.58913),
        (-111.816, 3.3, None),
        (-22.999, 1.3, 1.80518),  # 20
        (-74.994, 9.1, None),
        (71.998, 4.1, 1.713),
        (-32.871, 0.1, None),
        (18.932, 1.0, 1.78472),
        (10.635, 2.4, None),  # 25
        (12.253, 4.0, 1.61762),
        (54.315, 5.0, None),
        (INF, 4.0, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4720181A/embodiment-5")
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
