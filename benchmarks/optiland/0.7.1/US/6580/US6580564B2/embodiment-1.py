"""Wide-angle zoom projection lens, 1.43 times. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d10, d17, d21, d25
    1: (INF, 0.125, 0.776, 0.94, 0.302, 0.215),
    2: (INF, 0.125, 0.555, 0.769, 0.378, 0.53),
    3: (INF, 0.125, 0.346, 0.51, 0.499, 0.879),
    4: (44.52, 0.07, 0.824, 0.94, 0.302, 0.215),
    5: (44.52, 0.07, 0.603, 0.769, 0.378, 0.53),
    6: (44.52, 0.07, 0.393, 0.51, 0.499, 0.879),
}


def rows(d8, d10, d17, d21, d25):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (2.872, 0.373, 1.713),  # 1
        (7.727, 0.008, None),
        (2.331, 0.129, 1.7725),
        (1.18, 0.331, None),
        (3.203, 0.106, 1.713),  # 5
        (1.232, 0.451, None),
        (-2.26, 0.1, 1.48749),
        (-2.089, d8, None),
        (-2.522, 0.099, 1.497),
        (4.434, d10, None),  # 10
        (-2.649, 0.084, 1.84666),
        (8.792, 0.208, 1.8042),
        (-2.667, 0.006, None),
        (-91.047, 0.129, 1.80518),
        (-3.869, 0.006, None),  # 15
        (2.917, 0.228, 1.80518),
        (15.061, d17, None),
        (1.416, 0.069, 1.80518),
        (1.108, 0.079, None),
        (1.202, 0.383, 1.51823),  # 20
        (-4.805, d21, None),
        (14.914, 0.048, 1.80518),
        (1.255, 0.074, None),
        (3.641, 0.125, 1.8061),
        (-5.57, d25, None),  # 25
        (-1.16, 0.088, 1.80518),
        (13.72, 0.279, 1.48749),
        (-1.499, 0.006, None),
        (6.854, 0.264, 1.713),
        (-2.454, 0.006, None),  # 30
        (3.405, 0.184, 1.84666),
        (-478.767, 0.396, None),
        (INF, 1.344, 1.51633),
        (INF, 0.03832919, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580564B2/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
