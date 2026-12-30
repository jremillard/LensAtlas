"""Zoom lens, 11 elements, 82 to 196 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d11, d16, d20
    1: (1.1868, 16.9583, 28.3704, 18.2528, 42.609714),
    2: (22.3649, 17.9175, 14.4865, 9.9993, 63.787645),
    3: (40.0861, 20.8296, 2.2849, 1.5677, 81.509158),
}


def rows(d4, d8, d11, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (56.408, 2.0, 1.80518),  # 1
        (41.65, 0.5, None),
        (44.449, 5.8, 1.5168),
        (-431.934, d4, None),
        (607.826, 1.5, 1.7481),  # 5
        (62.671, 1.0, None),
        (68.968, 2.5, 1.79504),
        (130.884, d8, None),
        (-39.957, 1.5, 1.79631),
        (237.119, 2.0, 1.80458),  # 10
        (-88.563, d11, None),
        (-550.854, 2.5, 1.62041),
        (-38.528, 0.2, None),
        (40.001, 4.5, 1.6228),
        (-32.042, 1.3, 1.79504),  # 15
        (INF, d16, None),
        (247.854, 2.7, 1.7847),
        (-51.977, 1.0, None),
        (-54.064, 1.5, 1.77279),
        (32.155, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5325233A/embodiment-3")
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
