"""Zoom lens, 10 elements, 100 to 190.975 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d9, d19
    1: (91.2871, 120.820928),
    2: (39.2561, 146.670061),
    3: (0.235, 183.714184),
}


def rows(d9, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (194.236, 19.4, 1.60311),  # 1
        (-2352.847, 3.3, None),
        (1956.251, 4.2, 1.6935),
        (67.296, 18.9, None),
        (578.411, 8.3, 1.71736),  # 5
        (-1049.234, 4.2, 1.72),
        (154.167, 17.0, None),
        (99.498, 10.8, 1.61293),
        (197.219, d9, None),
        (169.87, 12.5, 1.52),  # 10
        (-427.556, 0.3, None),
        (79.709, 12.5, 1.52),
        (337.201, 0.3, None),
        (55.199, 12.5, 1.52),
        (89.146, 10.8, None),  # 15
        (457.998, 4.2, 1.80518),
        (47.719, 14.4, None),
        (161.673, 10.5, 1.64831),
        (-151.051, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4169660A/embodiment-4")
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
