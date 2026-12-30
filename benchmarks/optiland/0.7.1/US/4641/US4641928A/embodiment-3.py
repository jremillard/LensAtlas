"""Zoom lens, 14 elements, 200 to 596 mm, f/9.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d24
    1: (4.856, 61.706, 67.463, 116.561623),
    2: (126.845, 1.044, 6.136, 116.563697),
}


def rows(d5, d11, d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (300.0, 2.5, 1.7552),  # 1
        (145.035, 6.0, 1.5168),
        (10000.0, 0.1, None),
        (207.952, 5.0, 1.5168),
        (-1332.443, d5, None),  # 5
        (-699.412, 3.0, 1.7552),
        (-147.0, 2.0, 1.76684),
        (108.126, 3.0, None),
        (-117.455, 2.0, 1.6968),
        (86.53, 3.0, 1.80518),  # 10
        (3180.161, d11, None),
        (270.0, 4.5, 1.6228),
        (-63.608, 1.8, 1.7552),
        (-137.0, d14, None),
        (84.416, 4.5, 1.48749),  # 15
        (-218.73, 14.3, None),
        (-135.948, 2.5, 1.80454),
        (-8260.0, 0.2, None),
        (48.395, 4.0, 1.5168),
        (59.585, 94.5, None),  # 20
        (-34.56, 2.5, 1.76684),
        (-93.11, 0.2, None),
        (300.0, 5.0, 1.62588),
        (-90.22, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4641928A/embodiment-3")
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
