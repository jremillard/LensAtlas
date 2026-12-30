"""Zoom lens, 9 elements, 36 to 102 mm, f/3.7 to 10.1. Optiland 0.7.1.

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

POSITIONS = {  # d12, d18
    1: (15.561, 4.325644),
    2: (8.047, 22.012511),
    3: (1.488, 65.748982),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (29.2, 2.3, 1.60342),  # 1
        (42.497, 2.9, None),
        (-23.729, 7.9, 1.84042),
        (-4198.277, 0.2, None),
        (24.144, 2.4, 1.79631),  # 5
        (12.587, 8.4, 1.53996),
        (-29.02, 0.2, None),
        (33.777, 1.8, 1.5186),
        (-240.696, 0.96, None),
        (INF, 1.2, None),  # 10
        (213.5, 1.2, 1.50137),
        (-121.178, d12, None),
        (-43.617, 3.0, 1.79668),
        (-21.917, 1.65, None),
        (-30.547, 1.2, 1.80411),  # 15
        (-800.0, 6.3, None),
        (-13.485, 1.2, 1.59319),
        (-43.08, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5229887A/embodiment-1")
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
