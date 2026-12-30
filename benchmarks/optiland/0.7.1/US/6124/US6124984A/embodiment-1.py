"""Camera lens, 7 elements, 6.15 to 17.5 mm, f/3.89 to 7.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d12, d16
    1: (11.9077, 1.8955, 0.999684),
    2: (3.5586, 7.6207, 0.999523),
    3: (0.8, 13.0033, 0.999573),
}


def rows(d3, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (473.7284, 0.8, 1.713),  # 1
        (7.5834, 1.5, 1.84666),
        (10.7996, d3, None),
        (4.4943, 1.05, 1.6516),
        (17.4628, 0.1, None),  # 5
        (5.2089, 1.05, 1.62041),
        (758.6627, 0.3, None),
        (INF, 1.0, None),
        (-5.1845, 0.8, 1.79504),
        (3.8581, 1.146, None),  # 10
        (20.6146, 1.4, 1.744),
        (-8.1272, d12, None),
        (15.6141, 1.5, 1.7725),
        (-14.226, 0.5, None),
        (INF, 3.05, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124984A/embodiment-1")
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
