"""Zoom lens, 9 elements, 36.044 to 32 mm, f/3.6 to 3.2. Optiland 0.7.1.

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

POSITIONS = {  # d10, d16
    1: (10.682, 9.512793),
    2: (1.427, 49.69005),
    3: (12.856, 5.640228),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (18.084, 3.3, 1.6516),  # 1
        (29.635, 2.2, None),
        (-25.459, 2.0, 1.79668),
        (9.975, 5.8, 1.57501),
        (-58.5, 0.6, None),  # 5
        (27.987, 4.5, 1.6228),
        (-11.96, 1.7, 1.86074),
        (-17.739, 2.65, None),
        (162.697, 1.2, 1.6727),
        (-162.697, d10, None),  # 10
        (-40.199, 2.7, 1.79504),
        (-16.389, 1.7, None),
        (-15.798, 1.2, 1.80384),
        (-37.517, 2.3, None),
        (-14.368, 1.3, 1.79668),  # 15
        (-67.522, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5436683A/embodiment-2")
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
