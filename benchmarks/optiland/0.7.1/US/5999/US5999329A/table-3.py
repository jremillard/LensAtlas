"""Zoom lens, 6 elements, 7.2 to 20.5 mm, f/3.98 to 6.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d6, d11, d15
    1: (9.3325, 0.3, 3.3994, 1.0),
    2: (3.9603, 0.6453, 8.4263, 1.0),
    3: (1.35, 1.2136, 10.4683, 1.0),
}


def rows(d2, d6, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-25.7444, 0.8, 1.51872),  # 1
        (6.5605, d2, None),
        (10.2058, 1.2, 1.74794),
        (-14.0342, 0.1, None),
        (3.7122, 1.3, 1.48914),  # 5
        (18.3887, d6, None),
        (INF, 1.0, None),
        (-12.4858, 0.8, 1.85504),
        (3.2281, 1.4, None),
        (82.582, 1.2, 1.48914),  # 10
        (-6.1375, d11, None),
        (-462.4788, 1.8, 1.73432),
        (-8.8696, 0.5, None),
        (INF, 3.05, 1.51872),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999329A/table-3")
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
