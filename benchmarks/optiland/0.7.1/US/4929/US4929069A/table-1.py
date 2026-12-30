"""Zoom lens, 6 elements, 36.001 to 68.802 mm, f/4.1 to 7.6. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12
    1: (11.3199, 9.868208),
    2: (6.4937, 23.227357),
    3: (3.1026, 41.166766),
}


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (16.372, 3.0, 1.56384),  # 1
        (37.477, 2.0, None),
        (-20.721, 1.5, 1.80454),
        (16.348, 0.45, None),
        (18.352, 7.55, 1.51835),  # 5
        (-16.096, 2.2, None),
        (23.475, 4.5, 1.51454),
        (-40.863, d8, None),
        (-22.036, 1.9, 1.80458),
        (-17.207, 5.77, None),  # 10
        (-13.148, 1.3, 1.90265),
        (-67.882, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929069A/table-1")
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
