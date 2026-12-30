"""Zoom lens, 11 elements, 28.8 to 25.503 mm, f/3.8 to 3.3. Optiland 0.7.1.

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

POSITIONS = {  # d14, d20
    1: (8.1969, 9.087348),
    2: (1.7236, 39.87024),
    3: (9.845, 5.671736),
}


def rows(d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (46.166, 1.5, 1.79668),  # 1
        (12.395, 2.8, None),
        (18.885, 4.8, 1.65128),
        (-106.837, 2.5, None),
        (-20.651, 4.2, 1.79631),  # 5
        (-27.033, 1.3, None),
        (58.849, 1.0, 1.79631),
        (10.254, 5.2, 1.58267),
        (-69.455, 1.2, None),
        (50.257, 4.6, 1.50137),  # 10
        (-8.928, 2.0, 1.80518),
        (-13.158, 2.28, None),
        (-36.427, 1.2, 1.53172),
        (-24.236, d14, None),
        (-51.853, 3.3, 1.79668),  # 15
        (-16.42, 1.4, None),
        (-15.631, 2.3, 1.7335),
        (-179.827, 4.0, None),
        (-12.43, 1.0, 1.7335),
        (-47.047, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5436683A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
