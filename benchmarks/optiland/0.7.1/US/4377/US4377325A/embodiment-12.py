"""Zoom lens, 9 elements, 102.43 to 193 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d6, d9, d15
    1: (4.856, 39.398, 3.793, 105.17141),
    2: (25.178, 19.076, 24.115, 105.068133),
    3: (39.773, 4.481, 38.71, 104.926676),
}


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (90.0, 8.12, 1.72),  # 1
        (-188.77, 2.54, 1.72151),
        (211.414, d3, None),
        (-88.728, 2.01, 1.72),
        (32.722, 5.1, 1.80518),  # 5
        (95.135, d6, None),
        (66.387, 1.46, 1.7847),
        (37.268, 12.28, 1.5112),
        (-67.633, d9, None),
        (87.09, 6.66, 1.741),  # 10
        (-126.453, 6.36, None),
        (-40.681, 2.58, 1.57501),
        (95.699, 5.36, None),
        (-34.928, 4.49, 1.757),
        (-28.783, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-12")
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
