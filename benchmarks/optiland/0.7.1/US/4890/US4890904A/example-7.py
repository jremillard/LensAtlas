"""Zoom lens, 18 elements, 28.77 to 132 mm, f/4 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d21, d33
    1: (1.0, 21.56, 10.15, 36.992428),
    2: (14.36, 10.55, 5.15, 58.668621),
    3: (38.58, 3.0, 1.0, 66.620539),
}


def rows(d6, d13, d21, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (425.516, 2.3, 1.80518),  # 1
        (53.639, 5.83, None),
        (152.656, 4.88, 1.58913),
        (-292.371, 0.1, None),
        (52.658, 7.17, 1.7725),  # 5
        (-338.909, d6, None),
        (141.965, 1.6, 1.83481),
        (21.556, 4.63, None),
        (-52.127, 1.5, 1.6968),
        (20.489, 5.66, 1.80518),  # 10
        (-57.491, 0.2, None),
        (-48.391, 1.5, 1.83481),
        (330.196, d13, None),
        (-145.975, 1.92, 1.48749),
        (-83.848, 0.1, None),  # 15
        (33.05, 5.48, 1.58144),
        (-90.638, 1.56, None),
        (-31.634, 1.7, 1.84666),
        (-165.547, 0.1, None),
        (56.27, 2.0, 1.6968),  # 20
        (91.193, d21, None),
        (53.411, 3.09, 1.7725),
        (1075.547, 0.1, None),
        (30.976, 11.0, 1.6779),
        (-36.545, 2.0, 1.71736),  # 25
        (-61.635, 0.76, None),
        (-109.923, 1.7, 1.834),
        (14.244, 6.24, 1.51454),
        (-338.736, 0.1, None),
        (154.64, 3.43, 1.68893),  # 30
        (-37.261, 1.96, None),
        (-17.782, 1.5, 1.83481),
        (-42.963, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4890904A/example-7")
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
