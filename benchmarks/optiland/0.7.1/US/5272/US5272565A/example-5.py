"""Zoom lens, 13 elements, 36 to 131 mm, f/4.6 to 5.84. Optiland 0.7.1.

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

POSITIONS = {  # d6, d23, d29
    1: (1.2, 18.886, 4.197466),
    2: (22.4, 8.444, 24.724484),
    3: (37.06, 1.253, 60.691593),
}


def rows(d6, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (-114.2995, 2.351, 1.834),  # 1
        (59.1085, 2.6106, None),
        (61.3886, 5.0, 1.60311),
        (-105.1551, 0.1804, None),
        (68.3659, 5.0, 1.58913),  # 5
        (-212.4572, d6, None),
        (-120.4624, 1.2, 1.7725),
        (24.6473, 0.5, None),
        (25.6237, 3.7799, 1.84666),
        (149.7744, 1.0, None),  # 10
        (INF, 22.0, 1.51633),
        (INF, 1.0, None),
        (INF, 3.0, None),
        (35.6829, 3.0, 1.58913),
        (-52.6212, 1.0, None),  # 15
        (-23.1055, 1.5, 1.84666),
        (-79.9297, 2.9179, None),
        (-532.7957, 1.5, 1.84666),
        (57.0737, 1.0, None),
        (-224.2628, 2.5575, 1.66672),  # 20
        (-31.2066, 0.1, None),
        (82.3983, 3.5, 1.60729),
        (-32.2539, d23, None),
        (-208.5758, 4.5, 1.80518),
        (-33.5853, 0.1, None),  # 25
        (-62.7615, 1.8803, 1.7725),
        (111.4715, 6.8745, None),
        (-19.7307, 2.0501, 1.7725),
        (-340.4524, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272565A/example-5")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
