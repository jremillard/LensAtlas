"""Projection zoom lens, 12 elements in five groups. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d21, d29
    1: (12.818, 14.576, 0.2, 0.18, 1.0),
    2: (7.1, 12.761, 3.205, 3.31, 1.0),
}


def rows(d6, d10, d14, d21, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (79.971, 5.035, 1.6451),  # 1
        (-998.751, 0.15, None),
        (67.492, 1.8, 1.5569),
        (23.691, 8.847, None),
        (-65.086, 1.8, 1.5994),  # 5
        (31.281, d6, None),
        (-161.501, 6.962, 1.744),
        (-51.457, 1.83, None),
        (40.839, 4.456, 1.7491),
        (-423.711, d10, None),  # 10
        (INF, 0.15, None),
        (34.659, 3.664, 1.5354),
        (-25.822, 1.5, 1.5807),
        (-51.645, d14, None),
        (397.031, 1.818, 1.7141),  # 15
        (21.915, 5.837, None),
        (-13.929, 1.501, 1.754),
        (59.422, 7.391, 1.5856),
        (-19.005, 0.15, None),
        (244.496, 4.966, 1.744),  # 20
        (-41.299, d21, None),
        (40.697, 5.372, 1.744),
        (-416.332, 3.0, None),
        (INF, 23.0, 1.5168),
        (INF, 4.0, None),  # 25
        (INF, 0.5, 1.523014),
        (INF, 1.0, None),
        (INF, 2.2, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7440194B1/example-1")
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
