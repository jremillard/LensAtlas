"""Zoom lens, 11 elements, 79.816 to 199.513 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d10, d19
    1: (1.404, 18.355, 30.487, 65.19),
    2: (26.881, 5.531, 17.836, 65.19),
    3: (40.315, 8.931, 1.0, 65.19),
}


def rows(d5, d7, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (78.528, 3.5, 1.785),  # 1
        (50.985, 11.6, 1.517),
        (-271.843, 0.35, None),
        (80.093, 4.0, 1.51),
        (106.058, d5, None),  # 5
        (-125.522, 1.5, 1.517),
        (54.778, d7, None),
        (-84.673, 1.5, 1.589),
        (30.794, 3.0, 1.785),
        (72.23, d10, None),  # 10
        (121.524, 4.0, 1.517),
        (-128.412, 0.2, None),
        (38.478, 6.2, 1.517),
        (-43.29, 1.5, 1.785),
        (-608.956, 20.194, None),  # 15
        (-559.111, 6.0, 1.785),
        (-56.639, 14.265, None),
        (-26.39, 1.5, 1.785),
        (-50.872, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4394072A/table-vii")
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
