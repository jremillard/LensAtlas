"""Zoom lens, 12 elements, 72 to 205 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (2.125, 30.606, 16.374, 58.514817),
    2: (27.179, 19.727, 2.2, 58.513685),
    3: (42.027, 1.369, 5.71, 58.513083),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (181.497, 2.5, 1.76182),  # 1
        (72.645, 6.45, 1.58913),
        (-702.67, 0.2, None),
        (82.059, 5.2, 1.58913),
        (3277.44, d5, None),  # 5
        (-343.864, 3.58, 1.84666),
        (-39.041, 1.5, 1.713),
        (51.689, 3.78, None),
        (-44.877, 1.5, 1.6968),
        (264.786, d10, None),  # 10
        (112.32, 5.8, 1.56883),
        (-29.355, 1.45, 1.7552),
        (-56.261, d13, None),
        (36.247, 6.0, 1.56883),
        (675.795, 7.18, None),  # 15
        (-138.188, 2.0, 1.80518),
        (172.386, 20.4, None),
        (171.169, 5.0, 1.58144),
        (-54.411, 9.48, None),
        (-25.62, 1.8, 1.713),  # 20
        (-48.663, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629292A/embodiment-3")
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
