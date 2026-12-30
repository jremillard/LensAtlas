"""Zoom lens, 14 elements, 66.923 to 194.091 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d26
    1: (2.208, 36.355, 10.982, 43.498342),
    2: (24.448, 23.26, 1.8, 43.519561),
    3: (37.516, 0.975, 11.017, 43.525393),
}


def rows(d5, d12, d15, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (127.97, 2.6, 1.78472),  # 1
        (58.416, 6.8, 1.6228),
        (INF, 0.15, None),
        (86.216, 4.6, 1.62299),
        (INF, d5, None),  # 5
        (-212.454, 1.7, 1.7432),
        (24.101, 3.4, 1.78472),
        (35.649, 4.0, None),
        (-53.172, 1.6, 1.7725),
        (95.653, 0.64, None),  # 10
        (68.31, 3.2, 1.78472),
        (-233.917, d12, None),
        (117.339, 5.8, 1.51112),
        (-30.722, 2.0, 1.78472),
        (-52.837, d15, None),  # 15
        (INF, 1.8494, None),
        (26.7721, 5.6, 1.50048),
        (5065.7532, 2.2, None),
        (-117.1642, 2.0, 1.8061),
        (190.9331, 19.9824, None),  # 20
        (72.4887, 3.6, 1.51742),
        (-57.4998, 10.9196, None),
        (-20.2962, 1.8, 1.7725),
        (-108.8218, 8.4955, None),
        (89.8728, 4.0, 1.51112),  # 25
        (-447.2719, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4568150A/embodiment-5")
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
