"""Zoom lens, 8 elements, 100 to 191.7 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (103.43, 104.709),
    2: (33.33, 133.3325),
    3: (2.85, 157.1872),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (103.566, 5.56, 1.65844),  # 1
        (62.8298, 29.11, None),
        (-1473.732, 3.61, 1.63854),
        (171.7279, 5.71, None),
        (89.5863, 10.56, 1.68893),  # 5
        (141.3738, d6, None),
        (113.3528, 7.5, 1.65844),
        (-1863.216, 0.42, None),
        (60.8953, 9.17, 1.60311),
        (185.7648, 6.94, None),  # 10
        (86.7785, 12.03, 1.60311),
        (124.0226, 2.92, None),
        (-1419.585, 7.55, 1.80518),
        (45.2119, 15.67, None),
        (144.819, 7.5, 1.63636),  # 15
        (-144.127, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4299452A/embodiment-2")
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
