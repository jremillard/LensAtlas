"""Zoom lens, 17 elements, 36.06 to 203 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d19, d31
    1: (1.23, 22.304, 15.502, 39.15949),
    2: (34.366, 3.17, 1.5, 80.353628),
}


def rows(d6, d13, d19, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (220.279, 2.4, 1.80518),  # 1
        (60.634, 1.98, None),
        (89.072, 6.87, 1.64),
        (-614.07, 0.1, None),
        (51.555, 7.8, 1.6968),  # 5
        (-2221.231, d6, None),
        (334.8, 1.5, 1.83481),
        (24.406, 6.93, None),
        (-64.7, 1.5, 1.6968),
        (22.5, 6.1, 1.84666),  # 10
        (-163.12, 1.46, None),
        (-41.075, 1.5, 1.804),
        (520.629, d13, None),
        (-540.0, 3.9, 1.48749),
        (-43.2, 0.1, None),  # 15
        (34.7, 7.1, 1.48749),
        (-65.5, 1.02, None),
        (-42.36, 1.5, 1.834),
        (-287.519, d19, None),
        (28.0, 5.7, 1.56873),  # 20
        (103.398, 0.1, None),
        (45.44, 6.5, 1.48749),
        (-68.597, 2.8, 1.80518),
        (-101.335, 1.41, None),
        (-1382.845, 2.3, 1.834),  # 25
        (17.287, 6.8, 1.54814),
        (-415.056, 0.55, None),
        (114.0, 5.0, 1.6727),
        (-114.0, 6.05, None),
        (-17.416, 1.7, 1.7725),  # 30
        (-28.53, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4890904A/example-4")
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
print(json.dumps(out))
