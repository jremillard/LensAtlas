"""Zoom lens, 10 elements, 39 to 107 mm, f/4.1 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d12, d18
    1: (3.0502, 5.1544, 13.6952, 7.389944),
    2: (12.327, 3.4619, 6.1109, 25.942363),
    3: (18.1566, 1.9829, 1.7602, 46.985085),
}


def rows(d3, d6, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (23.7089, 1.3, 1.80518),  # 1
        (17.2905, 3.0, 1.62041),
        (60.0753, d3, None),
        (-22.3825, 1.0, 1.78797),
        (17.1966, 2.5, 1.75692),  # 5
        (-61.4441, d6, None),
        (INF, 1.0, None),
        (962.3482, 2.0, 1.62041),
        (-42.4347, 0.1, None),
        (44.7533, 3.0, 1.5186),  # 10
        (-11.0879, 1.0, 1.78472),
        (-18.6202, d12, None),
        (-34.0671, 2.6, 1.78472),
        (-17.1462, 1.3, None),
        (-17.9753, 1.3, 1.713),  # 15
        (-112.1175, 4.0, None),
        (-16.0, 1.2, 1.713),
        (-57.7215, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5493447A/embodiment-3")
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
