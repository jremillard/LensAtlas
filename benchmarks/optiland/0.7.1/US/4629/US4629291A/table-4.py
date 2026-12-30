"""Zoom lens, 15 elements, 41 to 195 mm, f/2.95 to 4.1. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d18, d27
    1: (1.0, 47.969, 14.245, 38.502),
    2: (17.567, 26.956, 4.978, 52.209),
    3: (26.928, 13.815, 2.626, 58.348),
    4: (31.136, 2.0, 0.5, 68.079),
}


def rows(d5, d12, d18, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (87.088, 6.073, 1.487),  # 1
        (-357.22, 0.2, None),
        (81.894, 6.904, 1.517),
        (-113.558, 2.0, 1.805),
        (-741.212, d5, None),  # 5
        (-145.203, 2.0, 1.85),
        (29.227, 5.027, None),
        (-40.72, 3.218, 1.617),
        (-28.743, 0.329, None),
        (-34.696, 2.0, 1.62),  # 10
        (30.644, 4.602, 1.847),
        (-836.811, d12, None),
        (INF, 0.0, None),
        (244.236, 3.347, 1.847),
        (-159.72, 0.2, None),  # 15
        (37.449, 7.464, 1.487),
        (-59.792, 1.5, 1.847),
        (128.574, d18, None),
        (34.377, 7.312, 1.694),
        (125.375, 12.722, None),  # 20
        (40.777, 1.5, 1.834),
        (17.194, 8.377, 1.529),
        (-45.367, 4.5, None),
        (-23.943, 1.5, 1.85),
        (50.26, 0.724, None),  # 25
        (56.06, 3.971, 1.847),
        (-75.126, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629291A/table-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
