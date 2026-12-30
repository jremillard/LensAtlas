"""Zoom lens for small film cameras, 11 elements, 12.2 to 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.61  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10, d21
    1: (15.1, 0.09, 15.05, 0.8, 8.77),
    2: (10.07, 5.11, 10.03, 5.83, 8.77),
    3: (7.72, 7.23, 7.91, 8.19, 8.77),
    4: (6.14, 8.49, 6.65, 9.76, 8.78),
    5: (3.79, 10.84, 4.3, 12.11, 8.77),
    6: (1.28, 13.36, 1.78, 14.62, 8.77),
    7: (0.02, 14.61, 0.76, 15.65, 8.76),
}


def rows(d2, d6, d8, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (581.26, 1.25, 1.781),  # 1
        (43.68, d2, None),
        (50.39, 4.85, 1.607),
        (-93.22, 0.09, None),
        (21.86, 4.85, 1.607),  # 5
        (52.6, d6, None),
        (-57.22, 0.8, 1.788),
        (20.805, d8, None),
        (24.71, 3.12, 1.487),
        (-48.55, d10, None),  # 10
        (8.075, 1.0, 1.517),
        (5.64, 1.71, 1.518),
        (5.96, 8.1, None),
        (16.0, 1.9, 1.693),
        (-16.0, 3.75, None),  # 15
        (-8.69, 3.4, 1.728),
        (17.9, 2.2, None),
        (-14.44, 1.7, 1.696),
        (-7.9, 0.1, None),
        (33.0, 1.22, 1.696),  # 20
        (-21.6, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4198129A/table-a")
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
out["bf_7"] = focus(lens)
print(json.dumps(out))
