"""Zoom lens for a compact camera, 10 elements, 38.7915 to 110.49 mm, f/3.9 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d3, d7, d9, d13, d19
    1: (2.6847, 5.9634, 1.2558, 14.0707, 9.3281),
    2: (15.2484, 1.507, 5.7123, 1.507, 52.484),
}


def rows(d3, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (65.46, 3.893, 1.5186),  # 1
        (-38.4022, 1.507, 1.86074),
        (-67.271, d3, None),
        (-22.0553, 1.256, 1.77279),
        (33.7444, 0.879, None),  # 5
        (26.5267, 1.884, 1.86074),
        (177.2058, d7, None),
        (67.5377, 1.758, 1.5186),
        (-34.0631, d9, None),
        (INF, 1.884, None),  # 10
        (40.6944, 3.265, 1.5186),
        (-12.2981, 1.507, 1.80518),
        (-24.0237, d13, None),
        (-255.2574, 2.888, 1.80518),
        (-27.2559, 1.322, None),  # 15
        (-35.5307, 1.381, 1.84042),
        (-237.2884, 4.078, None),
        (-15.5029, 1.507, 1.77279),
        (-294.6632, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-17")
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
