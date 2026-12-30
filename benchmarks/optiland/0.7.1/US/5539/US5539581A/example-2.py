"""Zoom lens, 8 elements, 36 to 77.6 mm, f/3.9 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (32.0443, 48.3565),
    2: (16.586, 59.2433),
    3: (2.448, 80.7059),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (48.724, 1.6, 1.79668),  # 1
        (20.296, 7.0, None),
        (-116.326, 1.5, 1.79668),
        (57.979, 1.7, None),
        (37.362, 3.9, 1.79504),  # 5
        (10564.59, d6, None),
        (30.628, 2.3, 1.61272),
        (140.573, 0.1, None),
        (34.587, 2.3, 1.6968),
        (128.595, 0.1, None),  # 10
        (23.566, 5.0, 1.48749),
        (-64.67, 5.4, 1.80384),
        (16.455, 5.0, None),
        (257.776, 2.2, 1.79668),
        (-50.006, 0.0, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539581A/example-2")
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
