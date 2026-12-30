"""Microfilm reader zoom lens 27.7 to 62.8 mm, 14 to 32 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (27.592, 37.209),
    2: (1.0, 64.331),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-868.22, 1.3, 1.834),  # 1
        (17.797, 1.42, None),
        (-43.933, 1.2, 1.834),
        (-153.369, 1.8, None),
        (33.187, 2.21, 1.7847),  # 5
        (-112.047, d6, None),
        (INF, 1.0, None),
        (57.411, 2.55, 1.741),
        (-79.23, 0.1, None),
        (19.688, 8.2, 1.48749),  # 10
        (-28.261, 6.28, 1.6727),
        (17.217, 2.56, None),
        (162.895, 2.0, 1.7725),
        (-40.416, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4746204A/example-1")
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
