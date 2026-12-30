"""Zoom lens, 8 elements, 6.15 to 17.5 mm, f/3.87 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (11.041, 1.902, 1.0),
    2: (3.1224, 7.3444, 1.0),
    3: (0.5, 12.45, 1.0),
}


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (76.2462, 0.8, 1.7725),  # 1
        (6.6277, 0.95, None),
        (7.1449, 1.5, 1.84666),
        (10.7265, d4, None),
        (INF, 1.0, None),  # 5
        (4.516, 1.3, 1.6516),
        (-27.594, 0.1, None),
        (4.8289, 1.3, 1.62041),
        (20.0406, 0.45, None),
        (-7.1739, 0.8, 1.79504),  # 10
        (3.1693, 1.0, None),
        (-49.2619, 1.3, 1.60342),
        (-8.1642, d13, None),
        (20.8166, 1.5, 1.7725),
        (-12.8199, 0.5, None),  # 15
        (INF, 3.05, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124984A/embodiment-2")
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
