"""Zoom lens, 10 elements, 38.8 to 98 mm, f/4.3 to 7.6. Optiland 0.7.1.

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

POSITIONS = {  # d3, d12, d18
    1: (2.7697, 16.3041, 10.57927),
    2: (11.4454, 7.6284, 27.983481),
    3: (17.818, 1.2559, 51.640117),
}


def rows(d3, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (39.1644, 3.516, 1.5186),  # 1
        (-47.843, 1.381, 1.86074),
        (-84.1902, d3, None),
        (-19.1336, 1.256, 1.7481),
        (16.6081, 3.077, 1.86074),  # 5
        (68.6075, 1.884, None),
        (INF, 1.884, None),
        (213.0947, 2.763, 1.5168),
        (-8.8659, 1.256, 1.80518),
        (-16.253, 0.126, None),  # 10
        (100.1872, 1.884, 1.62041),
        (-23.1243, d12, None),
        (-55.4179, 2.888, 1.80518),
        (-23.1413, 1.381, None),
        (-33.4423, 1.381, 1.84042),  # 15
        (-77.4639, 3.516, None),
        (-16.8638, 1.507, 1.77279),
        (-188.6525, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5606460A/table-1")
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
