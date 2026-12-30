"""Camera viewfinder eyepiece with focusing, 3 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d7, d9
    1: (467.29, 1.3865, 15.4598, 2.8068),
    2: (-1851.852, 6.7681, 9.0592, 3.7424),
    3: (-312.5, 12.1515, 2.8236, 4.678),
}


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 25.0739, None),  # 1
        (INF, 2.8068, 1.51633),
        (INF, d3, None),
        (89.8226, 15.3437, 1.63854),
        (-89.8226, 0.3742, None),  # 5
        (93.7708, 3.5553, 1.717),
        (INF, d7, None),
        (-99.0457, 2.8068, 1.78472),
        (99.0457, d9, None),
        (INF, 104.7865, 1.79952),  # 10
        (INF, 0.05, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4509831A/embodiment-3")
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
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
