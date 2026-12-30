"""Zoom lens, 10 elements, 38.796 to 110.533 mm, f/3.9 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d8, d12, d18
    1: (2.6847, 5.9634, 1.2558, 14.0707, 9.505905),
    2: (15.2484, 1.507, 5.7123, 1.5071, 52.52893),
}


def rows(d3, d6, d8, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (53.8434, 3.893, 1.5186),  # 1
        (-39.8476, 1.507, 1.86074),
        (-67.6229, d3, None),
        (-21.7663, 1.256, 1.79668),
        (31.6545, 2.763, 1.86074),  # 5
        (-203.4848, d6, None),
        (-84.5769, 1.758, 1.58913),
        (-26.0816, d8, None),
        (INF, 1.884, None),
        (34.9165, 3.265, 1.5186),  # 10
        (-12.1485, 1.507, 1.80518),
        (-20.8015, d12, None),
        (-79.6581, 2.888, 1.80518),
        (-24.1267, 0.628, None),
        (-65.6891, 1.381, 1.84042),  # 15
        (653.3201, 4.772, None),
        (-14.8026, 1.507, 1.77279),
        (-567.1514, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-19")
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
