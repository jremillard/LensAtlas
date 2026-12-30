"""Compact zoom lens for 35 mm film, f = 29 to 38.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (1.785, 11.865, 6.572),
    2: (0.587, 10.283, 14.819),
    3: (1.209, 11.114, 10.049),
}


def rows(d4, d10, d12):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-25.413, 1.0, 1.6425),  # 1
        (539.321, 1.1, None),
        (-18.363, 1.0, 1.48914),
        (172.107, d4, None),
        (29.116, 1.933, 1.51872),  # 5
        (-17.823, 0.2, None),
        (12.308, 2.6, 1.59142),
        (-14.03, 5.44, 1.8393),
        (-83.692, 0.392, None),
        (INF, d10, None),  # 10
        (-6.747, 1.2, 1.48914),
        (-12.213, d12, None),
        (INF, 5.003, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268792A/embodiment-11")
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
