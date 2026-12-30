"""Zoom lens, 12 elements, 72.17 to 290 mm, f/4.1 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (5.0, 30.38, 29.1, 47.007469),
    2: (36.83, 17.45, 10.2, 65.915583),
    3: (59.83, 3.15, 1.5, 74.606808),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (107.246, 7.13, 1.48749),  # 1
        (-492.643, 0.1, None),
        (213.24, 7.8, 1.48749),
        (-117.139, 2.5, 1.80518),
        (-376.476, d5, None),  # 5
        (292.03, 4.83, 1.80518),
        (-31.295, 1.5, 1.6968),
        (49.405, 3.45, None),
        (-39.756, 1.5, 1.7725),
        (153.755, d10, None),  # 10
        (87.646, 6.97, 1.58913),
        (-25.54, 1.5, 1.80518),
        (-51.674, d13, None),
        (32.616, 4.93, 1.48749),
        (176.72, 30.92, None),  # 15
        (52.011, 4.28, 1.5927),
        (-88.688, 1.76, None),
        (-32.072, 1.5, 1.834),
        (35.865, 1.76, None),
        (39.037, 5.28, 1.6727),  # 20
        (-230.058, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4836663A/example-2")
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
