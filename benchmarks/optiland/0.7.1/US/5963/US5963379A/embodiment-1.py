"""Zoom lens, 7 elements, 28.5 to 58.8 mm, f/3.5 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d18
    1: (INF, 21.76423, 38.40663),
    2: (INF, 8.81781, 48.29715),
    3: (INF, 1.00885, 60.60537),
    4: (373.999, 25.4948, 38.40663),
    5: (373.954, 12.54838, 48.29715),
    6: (373.955, 4.73942, 60.60537),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 2.6, None),  # 1
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),
        (24.0425, 1.5, 1.80384),
        (14.4776, 6.5, None),  # 5
        (-493.48, 1.5, 1.79631),
        (24.4045, 1.0, None),
        (21.5255, 3.5, 1.804581),
        (93.0678, d9, None),
        (34.4403, 2.2, 1.6968),  # 10
        (-227.8123, 0.1, None),
        (14.2791, 3.2, 1.61272),
        (106.7461, 1.2, None),
        (INF, 1.2, None),
        (-63.5976, 1.2, 1.7552),  # 15
        (13.6618, 1.6, None),
        (225.289, 3.3, 1.60342),
        (-20.6444, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5963379A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[3:9]))
out["fg2"] = focal_length(build(table[9:18]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
