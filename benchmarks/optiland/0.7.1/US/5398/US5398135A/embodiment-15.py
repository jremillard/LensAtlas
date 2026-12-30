"""Zoom lens, 7 elements, 39.2 to 102 mm, f/4.6 to 9.2. Optiland 0.7.1.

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
    1: (14.04, 8.653018),
    2: (8.03, 30.151092),
    3: (4.3, 64.915535),
}


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (19.281, 2.38, 1.56732),  # 1
        (59.527, 1.47, None),
        (-22.688, 2.99, 1.835),
        (10.85, 9.0, 1.63854),
        (-27.173, 0.1, None),  # 5
        (31.164, 3.83, 1.48749),
        (-21.004, d7, None),
        (-35.612, 2.85, 1.58144),
        (-15.663, 2.7, None),
        (-14.677, 1.5, 1.7725),  # 10
        (-88.065, 3.31, None),
        (-13.779, 1.5, 1.48749),
        (-35.118, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-15")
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
