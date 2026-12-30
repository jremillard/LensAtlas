"""Zoom lens, 9 elements, 46.3 to 72.8 mm, f/4.14 to 5.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d19
    1: (19.70693, 15.458221),
    2: (8.59884, 24.02996),
    3: (1.9983, 32.038603),
}


def rows(d4, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (180.6731, 2.0, 1.748099),  # 1
        (25.7624, 12.4, None),
        (31.9892, 3.5, 1.860741),
        (40.9794, d4, None),
        (92.3941, 4.0, 1.61272),  # 5
        (-48.2802, 0.1, None),
        (34.5105, 5.0, 1.58913),
        (-379.0352, 1.3, None),
        (-42.9964, 2.0, 1.79504),
        (98.184, 1.2, None),  # 10
        (-69.3931, 4.0, 1.5168),
        (-29.0307, 4.0, None),
        (INF, 15.8, None),
        (-566.3384, 4.3, 1.5168),
        (-65.4513, 18.95, None),  # 15
        (-20.6498, 2.0, 1.796681),
        (-45.7446, 0.1, None),
        (1938.595, 4.8, 1.79631),
        (-118.637, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5801887A/table-2")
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
