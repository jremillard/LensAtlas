"""Zoom lens, 7 elements, 39.3 to 101.3 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (13.46, 8.133221),
    2: (7.64, 28.212641),
    3: (4.0, 60.582886),
}


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (20.924, 2.91, 1.51823),  # 1
        (144.58, 1.48, None),
        (-28.862, 6.52, 1.8475),
        (10.362, 9.42, 1.64328),
        (-38.35, 0.17, None),  # 5
        (28.908, 4.5, 1.497),
        (-20.864, d7, None),
        (-40.286, 2.76, 1.62012),
        (-16.815, 2.59, None),
        (-15.594, 1.5, 1.713),  # 10
        (-178.68, 3.58, None),
        (-13.497, 1.5, 1.497),
        (-44.178, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-13")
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
