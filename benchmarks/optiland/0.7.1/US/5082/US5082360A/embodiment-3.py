"""Zoom lens, 11 elements, 82.0046 to 102.0048 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20
    1: (2.8278, 43.0289),
    2: (2.1284, 51.1962),
    3: (1.5662, 59.3625),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (18.075, 3.3, 1.6516),  # 1
        (29.608, 2.2, None),
        (-25.473, 2.0, 1.79668),
        (9.973, 5.8, 1.57501),
        (-58.411, 0.6, None),  # 5
        (27.978, 4.5, 1.6228),
        (-11.948, 1.7, 1.86074),
        (-17.729, 2.65, None),
        (162.604, 1.2, 1.6727),
        (-162.608, d10, None),  # 10
        (-40.229, 2.7, 1.79504),
        (-16.374, 1.7, None),
        (-15.801, 1.2, 1.80384),
        (-37.433, 2.3, None),
        (-14.363, 1.3, 1.79668),  # 15
        (-67.732, 0.2, None),
        (-150.505, 2.0, 1.59507),
        (-29.802, 1.3, None),
        (-24.807, 1.0, 1.77279),
        (-89.161, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5082360A/embodiment-3")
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
