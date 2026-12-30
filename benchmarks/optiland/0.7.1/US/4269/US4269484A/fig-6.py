"""Zoom lens for film cameras with 30 times range, 20 elements, 10 to 300 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 30  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d12, d16, d19, d24, d37
    1: (1.75, 38.08, 27.0, 3.64, 38.23, 32.1),
    2: (12.49, 35.49, 4.46, 28.76, 27.49, 32.1),
    3: (19.68, 32.53, 2.2, 33.97, 20.3, 32.1),
    4: (26.88, 27.35, 4.46, 36.92, 13.1, 32.1),
    5: (34.38, 14.85, 15.0, 38.87, 5.6, 32.1),
    6: (37.62, 2.22, 27.0, 39.57, 2.36, 32.1),
}


def rows(d5, d12, d16, d19, d24, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (129.83, 5.0, 1.788),  # 1
        (INF, 0.05, None),
        (49.0, 12.5, 1.719),
        (-73.1, 2.0, 1.721),
        (65.84, d5, None),  # 5
        (150.0, 1.85, 1.62),
        (31.05, 2.85, None),
        (114.0, 1.5, 1.62),
        (26.1, 5.5, None),
        (-53.0, 6.5, 1.784),  # 10
        (-18.5, 1.0, 1.788),
        (-3076.27, d12, None),
        (-155.0, 1.5, 1.625),
        (52.0, 1.25, None),
        (91.0, 9.0, 1.696),  # 15
        (-37.39, d16, None),
        (28.9, 7.5, 1.589),
        (-62.5, 2.0, 1.62),
        (75.0, d19, None),
        (INF, 1.35, 1.691),  # 20
        (28.75, 2.5, None),
        (-142.0, 0.85, 1.62),
        (9.4, 3.5, 1.62),
        (28.63, d24, None),
        (935.0, 2.0, 1.647),  # 25
        (28.75, 6.0, 1.623),
        (-44.6, 1.0, None),
        (INF, 5.0, 1.568),
        (INF, 3.3, None),
        (39.15, 7.0, 1.744),  # 30
        (248.55, 12.35, None),
        (-50.0, 13.75, 1.805),
        (50.0, 1.55, None),
        (667.0, 7.45, 1.67),
        (-38.7, 0.25, None),  # 35
        (40.0, 7.25, 1.62),
        (-194.55, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4269484A/fig-6")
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
print(json.dumps(out))
