"""Zoom lens, 10 elements, 80.02 to 193.905 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d7, d10, d17
    1: (3.12, 10.0, 48.109, 69.1),
    2: (29.93, 7.914, 23.361, 69.1),
    3: (34.13, 25.583, 1.5, 69.1),
}


def rows(d5, d7, d10, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (81.696, 3.0, 1.785),  # 1
        (56.586, 9.0, 1.517),
        (-645.055, 0.35, None),
        (177.622, 3.4, 1.517),
        (478.244, d5, None),  # 5
        (-349.635, 2.8, 1.517),
        (152.834, d7, None),
        (-96.724, 1.8, 1.658),
        (26.756, 4.5, 1.785),
        (60.178, d10, None),  # 10
        (29.226, 8.5, 1.569),
        (-26.067, 1.5, 1.785),
        (-295.353, 14.002, None),
        (276.742, 3.6, 1.785),
        (-36.733, 6.452, None),  # 15
        (-21.177, 1.5, 1.673),
        (-136.403, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4394072A/table-i")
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
