"""Zoom lens, embodiment 2, f/4 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d16, d22
    1: (1.593, 20.673, 18.998, 37.505),
    2: (20.657, 13.76, 18.234, 45.182),
    3: (39.794, 1.282, 19.006, 56.888),
}


def rows(d3, d8, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (81.878, 1.6, 1.80518),  # 1
        (43.442, 5.63, 1.65844),
        (-336.239, d3, None),
        (-321.811, 1.2, 1.63854),
        (19.952, 3.43, 1.80518),  # 5
        (53.67, 2.11, None),
        (-52.988, 1.0, 1.7725),
        (97.11, d8, None),
        (71.995, 3.26, 1.51155),
        (-71.995, 0.15, None),  # 10
        (47.309, 4.5, 1.5168),
        (-47.309, 1.1, 1.83606),
        (6110.308, 0.15, None),
        (44.902, 2.6, 1.5168),
        (509.906, 1.43, None),  # 15
        (INF, d16, None),
        (INF, 12.45, None),
        (66.812, 3.43, 1.64769),
        (-37.447, 1.1, 1.63854),
        (-160.955, 2.5, None),  # 20
        (-24.353, 1.1, 1.7725),
        (-134.811, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5903398A/embodiment-2")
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
