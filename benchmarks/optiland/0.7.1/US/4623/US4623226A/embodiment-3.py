"""Zoom lens, 11 elements, 67 to 194 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20
    1: (1.7124, 39.996, 38.505571),
    2: (25.239, 26.175, 38.50639),
    3: (39.059, 2.649, 38.508456),
}


def rows(d5, d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (521.929, 4.6, 1.48749),  # 1
        (-148.682, 0.12, None),
        (74.46, 6.7, 1.48749),
        (-142.408, 2.45, 1.78472),
        (-1072.34, d5, None),  # 5
        (-1038.913, 4.2, 1.78472),
        (-46.05, 1.44, 1.50378),
        (37.918, 4.98, None),
        (-37.452, 1.44, 1.7432),
        (558.858, d10, None),  # 10
        (75.737, 4.3, 1.617),
        (-39.819, 2.4, None),
        (-35.412, 2.0, 1.78472),
        (-88.372, 0.5, None),
        (48.024, 4.98, 1.6779),  # 15
        (119.043, 60.027, None),
        (-22.124, 2.21, 1.744),
        (-30.941, 0.15, None),
        (63.309, 6.4, 1.62012),
        (-394.827, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4623226A/embodiment-3")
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
