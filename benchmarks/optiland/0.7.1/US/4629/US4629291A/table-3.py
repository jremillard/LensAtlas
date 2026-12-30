"""Zoom lens, 14 elements, 28.8 to 131 mm, f/3.35 to 4.58. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d18, d27
    1: (0.59, 22.505, 14.738, 50.838),
    2: (14.896, 13.453, 9.485, 61.441),
    3: (26.611, 6.794, 4.428, 71.438),
    4: (35.526, 1.4, 0.908, 76.395),
}


def rows(d6, d13, d18, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (117.991, 2.457, 1.805),  # 1
        (54.142, 0.5, None),
        (52.81, 8.745, 1.487),
        (-235.507, 0.098, None),
        (46.387, 3.994, 1.669),  # 5
        (109.182, d6, None),
        (78.065, 1.572, 1.834),
        (17.446, 5.632, None),
        (-63.185, 2.6, 1.487),
        (-27.228, 0.6, None),  # 10
        (-24.362, 1.179, 1.607),
        (18.665, 3.9, 1.805),
        (103.807, d13, None),
        (INF, 0.984, None),
        (54.492, 3.184, 1.834),  # 15
        (-151.054, 1.05, None),
        (-34.038, 1.818, 1.785),
        (-59.328, d18, None),
        (42.022, 5.795, 1.541),
        (-71.425, 0.098, None),  # 20
        (81.622, 13.049, 1.517),
        (-23.616, 1.209, 1.805),
        (40.481, 2.0, None),
        (-146.646, 2.5, 1.622),
        (-38.272, 0.197, None),  # 25
        (120.413, 2.5, 1.785),
        (-124.605, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629291A/table-3")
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
print(json.dumps(out))
