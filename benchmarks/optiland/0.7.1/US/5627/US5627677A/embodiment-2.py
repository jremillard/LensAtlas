"""Converter lens, 14 elements, 352.8 mm, f/3.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d24, d29
    1: (INF, 23.588, 52.29),
    2: (25798.4, 35.992, 39.886),
}


def rows(d24, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (INF, 4.0, 1.5168),  # 1
        (INF, 0.6, None),
        (117.215, 14.4, 1.49782),
        (9900.139, 0.3, None),
        (121.682, 16.8, 1.49782),  # 5
        (-409.936, 4.1, None),
        (-335.168, 4.7, 1.7495),
        (478.702, 34.72, None),
        (105.785, 3.5, 1.6968),
        (35.547, 14.4, 1.59319),  # 10
        (180.465, 5.042, None),
        (-13034.117, 6.6, 1.80384),
        (-80.574, 2.3, 1.58913),
        (119.999, 5.1, None),
        (-174.189, 2.3, 1.67025),  # 15
        (65.069, 15.956, None),
        (147.298, 7.6, 1.49782),
        (-71.751, 2.5, None),
        (-54.416, 2.3, 1.80458),
        (-175.616, 9.4, None),  # 20
        (-269.771, 5.4, 1.74),
        (-66.843, 33.6, None),
        (INF, 2.0, 1.5168),
        (INF, d24, None),
        (11292.241, 6.7, 1.61293),  # 25
        (-40.0, 1.8, 1.84042),
        (-60.918, 4.0, None),
        (-73.775, 2.0, 1.84042),
        (563.228, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5627677A/embodiment-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
