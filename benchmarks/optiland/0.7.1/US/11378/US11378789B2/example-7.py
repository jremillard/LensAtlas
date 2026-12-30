"""Zoom lens, 20 elements, 72 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d22, d27, d38
    1: (2.362, 56.484, 0.571, 10.219, 1.5, 54.022878),
    2: (38.535, 20.311, 0.751, 8.427, 3.112, 54.022434),
    3: (57.846, 1.0, 0.4, 10.39, 1.5, 54.022758),
}


def rows(d5, d13, d18, d22, d27, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (209.217, 2.0, 1.71736),  # 1
        (104.417, 7.637, 1.49782),
        (-2092.173, 0.1, None),
        (112.007, 6.134, 1.59319),
        (1164.045, d5, None),  # 5
        (63.157, 1.8, 1.85026),
        (34.56, 8.096, None),
        (-115.209, 1.8, 1.59319),
        (110.406, 0.1, None),
        (52.334, 5.333, 1.84666),  # 10
        (-8886.035, 2.187, None),
        (-88.86, 1.8, 1.788),
        (207.358, d13, None),
        (95.395, 3.759, 2.00069),
        (-2800.83, 0.1, None),  # 15
        (47.756, 3.817, 1.734),
        (95.816, 8.59, None),
        (INF, d18, None),
        (180.046, 1.8, 1.902),
        (33.85, 1.911, None),  # 20
        (58.38, 3.548, 1.816),
        (394.711, d22, None),
        (93.269, 6.62, 1.70154),
        (-33.861, 1.8, 2.001),
        (-218.531, 0.1, None),  # 25
        (46.267, 5.899, 1.49782),
        (-64.616, d27, None),
        (-485.482, 1.8, 1.84666),
        (42.126, 4.733, None),
        (-162.582, 1.2, 1.79504),  # 30
        (133.214, 2.639, None),
        (-291.694, 4.59, 1.84666),
        (-26.915, 1.2, 1.68893),
        (95.843, 7.845, None),
        (84.273, 6.483, 2.001),  # 35
        (-52.568, 6.934, None),
        (-38.8, 1.8, 2.001),
        (-91.801, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11378789B2/example-7")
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
