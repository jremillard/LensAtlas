"""Zoom lens, 16 elements, 1 to 7.609 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d34
    1: (0.246, 4.77, 0.33, 1.215037),
    2: (3.449, 1.168, 0.73, 1.214793),
    3: (4.61, 0.406, 0.33, 1.215708),
}


def rows(d6, d11, d14, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (14.306, 0.364, 1.80518),  # 1
        (6.179, 0.409, None),
        (6.639, 1.43, 1.60311),
        (-15.984, 0.013, None),
        (5.119, 0.689, 1.60311),  # 5
        (10.986, d6, None),
        (6.339, 0.13, 1.744),
        (1.766, 0.604, None),
        (-2.332, 0.13, 1.65844),
        (2.332, 0.429, 1.80518),  # 10
        (-206.861, d11, None),
        (-2.838, 0.117, 1.6935),
        (10.546, 0.195, 1.80518),
        (-79.901, d14, None),
        (-19.296, 0.26, 1.60311),  # 15
        (-4.609, 0.013, None),
        (6.787, 0.364, 1.60311),
        (-6.787, 0.13, None),
        (INF, 1.43, 1.51633),
        (INF, 0.806, None),  # 20
        (3.599, 0.399, 1.60311),
        (349.668, 0.024, None),
        (4.403, 0.411, 1.60311),
        (-17.035, 0.11, None),
        (-4.185, 0.13, 1.80518),  # 25
        (7.739, 1.434, None),
        (9.492, 0.444, 1.6485),
        (-2.812, 0.019, None),
        (3.441, 0.38, 1.63636),
        (-5.82, 0.052, None),  # 30
        (-3.074, 0.13, 1.80518),
        (11.022, 0.087, None),
        (INF, 0.884, 1.63854),
        (INF, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4240698A/embodiment-3")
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
