"""Zoom lens, 9 elements, 100 to 186.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (60.76, 9.02, 106.497032),
    2: (26.61, 34.38, 106.306953),
    3: (3.28, 67.12, 105.629164),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (94.354, 4.42, 1.6968),  # 1
        (44.247, 19.35, None),
        (-387.983, 3.59, 1.6968),
        (410.861, 0.28, None),
        (63.918, 7.24, 1.7552),  # 5
        (97.865, d6, None),
        (85.164, 8.83, 1.6516),
        (-305.402, 6.61, None),
        (53.253, 10.75, 1.62041),
        (-129.178, 2.53, 1.76182),  # 10
        (553.391, 5.6, None),
        (-189.913, 2.35, 1.783),
        (49.284, 4.54, None),
        (-358.404, 5.52, 1.72825),
        (-66.234, d15, None),  # 15
        (-99.29, 4.58, 1.50137),
        (-96.695, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4730907A/embodiment-1")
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
