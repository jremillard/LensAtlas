"""Zoom lens, 10 elements, 36.342 to 78.007 mm, f/3.6 to 7.7. Optiland 0.7.1.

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

POSITIONS = {  # d13, d19
    1: (10.05, 10.028643),
    2: (4.7166, 27.631089),
    3: (1.3266, 51.664138),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (16.467, 2.95, 1.53172),  # 1
        (143.568, 1.3, None),
        (-60.0, 1.5, 1.84042),
        (25.691, 1.6, None),
        (-13.297, 2.0, 1.62588),  # 5
        (-27.309, 0.2, None),
        (324.686, 3.0, 1.7495),
        (-27.406, 0.2, None),
        (30.719, 4.0, 1.51454),
        (-9.917, 1.0, 1.86074),  # 10
        (-16.255, 1.63, None),
        (-181.309, 1.2, 1.86074),
        (-66.004, d13, None),
        (-33.624, 2.7, 1.80458),
        (-14.653, 1.75, None),  # 15
        (-12.501, 1.2, 1.834),
        (-49.501, 2.1, None),
        (-17.095, 1.3, 1.834),
        (-36.399, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-11")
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
