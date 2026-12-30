"""Zoom lens, 20 elements, 7.09999 to 16.79752 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20  # not given in the patent
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d11, d16, d35
    1: (0.4552, 68.35847, 1.97315, 9.3),
    2: (15.4552, 45.244, 10.0877, 9.3),
}


def rows(d6, d11, d16, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (176.92087, 1.7, 1.80518),  # 1
        (58.38933, 0.36558, None),
        (62.19996, 8.5, 1.64),
        (-191.8179, 0.2, None),
        (39.6574, 6.5, 1.64),  # 5
        (143.01739, d6, None),
        (129.78502, 1.0, 1.713),
        (16.80761, 5.3, None),
        (-34.01836, 1.1, 1.6968),
        (18.9559, 4.65, 1.80518),  # 10
        (92.16712, d11, None),
        (-838.2752, 1.19, 1.80518),
        (52.24124, 6.98, 1.64),
        (-38.78419, 0.2, None),
        (38.18037, 3.71, 1.6516),  # 15
        (307.1052, d16, None),
        (-57.6057, 0.8, 1.65844),
        (19.4725, 2.5, 1.7847),
        (52.49, 2.35, None),
        (INF, 11.0, 1.63854),  # 20
        (INF, 6.29, None),
        (23.66123, 3.24, 1.762),
        (68.22152, 2.73, None),
        (11.87949, 3.07, 1.713),
        (19.40767, 1.87, 1.80518),  # 25
        (8.62434, 6.0, None),
        (-14.71268, 1.0, 1.80518),
        (48.53416, 3.73, 1.691),
        (-20.15659, 0.56, None),
        (95.96153, 2.06, 1.6668),  # 30
        (-36.77944, 0.1, None),
        (19.73249, 1.98, 1.58267),
        (-413.07403, 1.2, None),
        (INF, 6.8, 1.63854),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4364642A/table-5")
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
print(json.dumps(out))
