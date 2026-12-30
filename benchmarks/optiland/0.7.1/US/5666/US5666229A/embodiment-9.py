"""Zoom lens, 9 elements, 38.567 to 109.982 mm, f/4.3 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d17
    1: (2.2306, 3.963, 2.8092, 15.8838, 9.76885),
    2: (16.3481, 1.463, 5.3092, 1.7662, 52.00269),
}


def rows(d3, d7, d9, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (41.6555, 3.875, 1.5186),  # 1
        (-40.9499, 1.5, 1.86074),
        (-69.3153, d3, None),
        (-22.5724, 1.25, 1.79668),
        (16.25, 0.875, None),  # 5
        (16.8559, 2.125, 1.80518),
        (82.9412, d7, None),
        (-699.6477, 1.875, 1.717),
        (-29.9783, d9, None),
        (INF, 1.875, None),  # 10
        (42.3084, 3.502, 1.5168),
        (-10.2134, 1.5, 1.80518),
        (-17.5701, d13, None),
        (-27.5027, 2.875, 1.86074),
        (-21.0986, 6.425, None),  # 15
        (-16.4134, 1.5, 1.77279),
        (683.1664, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-9")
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
