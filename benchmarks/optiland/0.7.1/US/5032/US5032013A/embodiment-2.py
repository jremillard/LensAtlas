"""Zoom lens, 15 elements, 36 to 103.01 mm, f/3.4 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d20, d28
    1: (3.037, 11.3322, 6.7821, 40.9778),
    2: (9.2942, 7.9442, 5.7181, 48.07527),
    3: (15.3765, 4.8434, 4.6125, 55.4503),
    4: (18.7415, 3.1116, 4.0069, 59.49008),
    5: (21.9615, 1.3554, 3.4641, 63.11119),
}


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (137.408, 1.4, 1.80458),  # 1
        (53.415, 7.2, 1.60311),
        (-139.017, 0.1, None),
        (34.337, 3.8, 1.5168),
        (78.487, d5, None),  # 5
        (740.488, 1.0, 1.80411),
        (16.353, 3.5, None),
        (-46.916, 1.0, 1.80411),
        (52.784, 0.1, None),
        (27.752, 4.0, 1.59507),  # 10
        (-35.267, 0.7, None),
        (-21.856, 1.0, 1.80411),
        (52.675, 2.45, 1.86074),
        (-67.847, d14, None),
        (40.454, 4.7, 1.6516),  # 15
        (-27.938, 0.7, None),
        (-22.564, 1.3, 1.79504),
        (-71.186, 0.1, None),
        (60.948, 2.5, 1.5168),
        (-374.469, d20, None),  # 20
        (23.344, 9.0, 1.5168),
        (21.651, 2.0, None),
        (76.755, 4.2, 1.5186),
        (-30.615, 0.1, None),
        (31.683, 4.4, 1.5168),  # 25
        (-47.253, 1.6, None),
        (-22.423, 1.4, 1.86994),
        (239.363, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5032013A/embodiment-2")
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
