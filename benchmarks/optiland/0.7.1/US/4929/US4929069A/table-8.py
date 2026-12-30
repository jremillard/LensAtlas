"""Zoom lens, 7 elements, 36.001 to 68.001 mm, f/4.1 to 7.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d14
    1: (12.8795, 9.667298),
    2: (6.9255, 24.706509),
    3: (2.8727, 44.039692),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (15.021, 2.5, 1.5186),  # 1
        (28.267, 2.5, None),
        (-18.935, 4.5, 1.80454),
        (29.135, 0.4, None),
        (43.318, 4.0, 1.51454),  # 5
        (-15.806, 0.5, None),
        (21.293, 2.0, 1.5186),
        (-79.469, 1.41, None),
        (119.06, 1.2, 1.5168),
        (-322.377, d10, None),  # 10
        (-20.493, 1.9, 1.80384),
        (-15.11, 4.0, None),
        (-12.12, 1.3, 1.80218),
        (-59.65, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4929069A/table-8")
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
