"""Zoom lens, 16 elements, 36 to 103 mm, f/3.5 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d20, d28
    1: (0.8538, 12.8367, 12.6321, 50.18324),
    2: (7.2418, 8.9466, 10.1342, 58.57757),
    3: (13.2838, 5.4856, 7.5531, 67.25127),
    4: (16.5795, 3.6129, 6.1302, 72.03246),
    5: (19.7208, 1.7637, 4.8381, 76.37511),
}


def rows(d6, d14, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (157.464, 1.3, 1.7847),  # 1
        (55.67, 0.4, None),
        (60.85, 7.0, 1.60311),
        (-126.45, 0.1, None),
        (32.52, 3.9, 1.60311),  # 5
        (62.803, d6, None),
        (74.1, 1.0, 1.79668),
        (17.1, 3.15, None),
        (-235.4, 3.5, 1.80518),
        (-19.92, 1.0, 1.79668),  # 10
        (-157.464, 2.7, None),
        (-22.2, 0.9, 1.713),
        (16.65, 3.4, 1.79631),
        (-1280.015, d14, None),
        (89.0, 4.2, 1.713),  # 15
        (-23.8, 0.3, None),
        (-21.2, 1.3, 1.80518),
        (-40.083, 0.1, None),
        (31.6, 2.5, 1.56883),
        (46.947, d20, None),  # 20
        (22.22, 4.0, 1.56384),
        (36.9, 1.5, 1.79631),
        (21.2, 2.0, None),
        (70.6, 4.0, 1.51835),
        (-31.6, 0.1, None),  # 25
        (-189.871, 5.5, 1.56384),
        (-16.261, 1.4, 1.79668),
        (-68.32, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5032013A/embodiment-3")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
