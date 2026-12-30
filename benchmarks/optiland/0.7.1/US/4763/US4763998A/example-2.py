"""Zoom lens, 13 elements, 1 to 5.52 mm, f/1.4 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d26
    1: (0.1127, 2.2738, 1.6135, 0.4587, 0.790194),
    2: (1.6217, 0.7648, 0.8188, 1.2534, 0.791335),
    3: (2.092, 0.2945, 0.2411, 1.8311, 0.796862),
}


def rows(d5, d10, d11, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (12.1932, 0.2173, 1.80518),  # 1
        (5.4181, 0.6941, 1.60311),
        (-11.5323, 0.0181, None),
        (3.2998, 0.3561, 1.62299),
        (6.3479, d5, None),  # 5
        (-36.2586, 0.3803, 1.84666),
        (-2.5477, 0.1086, 1.6968),
        (1.996, 0.4241, None),
        (-2.0773, 0.1207, 1.77256),
        (-19.7915, d10, None),  # 10
        (INF, d11, None),
        (208.1219, 0.1207, 1.84666),
        (2.5604, 0.4225, 1.6968),
        (-3.4792, 0.0181, None),
        (4.0314, 0.4467, 1.7725),  # 15
        (-7.6102, d16, None),
        (-2.0944, 0.1207, 1.51633),
        (12.3126, 0.9457, None),
        (6.6933, 0.4225, 1.65844),
        (-3.1399, 0.0181, None),  # 20
        (2.1461, 0.1207, 1.84666),
        (1.4045, 0.2258, None),
        (2.4569, 0.4587, 1.6968),
        (-7.9511, 0.2414, None),
        (INF, 0.664, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4763998A/example-2")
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
