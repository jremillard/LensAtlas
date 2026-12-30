"""Zoom lens, 13 elements, 50 to 135 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d11, d14, d23
    1: (INF, 1.762, 32.445, 7.286, 40.454),
    2: (INF, 37.798, 3.146, 0.55, 40.454),
    3: (424.276, 6.45, 35.681, 9.05, 40.454),
}


def rows(d5, d11, d14, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (120.0, 1.752, 1.80518),  # 1
        (55.327, 8.0, 1.6779),
        (280.5, 0.103, None),
        (70.672, 5.2, 1.67003),
        (475.687, d5, None),  # 5
        (-628.76, 1.29, 1.6968),
        (22.563, 4.566, None),
        (-266.087, 1.191, 1.6583),
        (73.045, 0.496, None),
        (32.767, 2.978, 1.80518),  # 10
        (102.146, d11, None),
        (-45.846, 0.6, 1.67025),
        (104.0, 3.2, 1.6223),
        (-103.464, d14, None),
        (87.999, 4.502, 1.62299),  # 15
        (-54.817, 0.1, None),
        (29.301, 6.503, 1.52),
        (-62.753, 2.001, 1.79504),
        (139.868, 35.507, None),
        (-17.098, 2.0, 1.67003),  # 20
        (-26.311, 0.1, None),
        (-1064.0, 4.0, 1.6228),
        (-53.091, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4448495A/embodiment-1")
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
