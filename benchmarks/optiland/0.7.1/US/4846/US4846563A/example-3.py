"""Zoom lens, 14 elements, 1 to 5.56 mm, f/1.6 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.0918, 1.5584, 0.235, 1.177387),
    2: (1.5297, 0.2615, 0.0939, 1.177562),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (4.9866, 0.0956, 1.80518),  # 1
        (2.4194, 0.5099, 1.51633),
        (-10.3364, 0.012, None),
        (2.1493, 0.3665, 1.60311),
        (12.1034, d5, None),  # 5
        (5.6408, 0.0637, 1.6968),
        (0.93, 0.2752, None),
        (-1.1983, 0.0637, 1.6968),
        (1.1988, 0.231, 1.84666),
        (10.8187, d10, None),  # 10
        (-2.2007, 0.0797, 1.713),
        (-40.7745, d12, None),
        (9.4928, 0.3585, 1.6968),
        (-1.7292, 0.0797, None),
        (INF, 0.1593, None),  # 15
        (3.139, 0.2788, 1.65844),
        (-7.0677, 0.1502, None),
        (-1.803, 0.0876, 1.84666),
        (-6.3846, 0.012, None),
        (1.599, 0.3027, 1.56384),  # 20
        (7.3765, 0.8126, None),
        (4.2344, 0.0637, 1.834),
        (1.2054, 0.07, None),
        (1.7071, 0.3266, 1.51823),
        (-2.353, 0.012, None),  # 25
        (3.0106, 0.1434, 1.51742),
        (-95.6033, 0.3187, None),
        (INF, 0.3187, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4846563A/example-3")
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
print(json.dumps(out))
