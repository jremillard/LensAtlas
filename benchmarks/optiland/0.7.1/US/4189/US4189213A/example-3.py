"""Zoom lens, 15 elements, 50 to 295.2 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.879, 102.313, 3.249, 39.732037),
    2: (41.998, 47.342, 18.099, 39.733847),
    3: (66.699, 0.629, 40.111, 39.734958),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (308.3, 2.0, 1.7495),  # 1
        (112.0, 12.5, 1.50032),
        (-401.4, 0.2, None),
        (107.8, 8.5, 1.52),
        (2970.199, d5, None),  # 5
        (3512.5, 2.0, 1.713),
        (48.5, 9.6, None),
        (-62.15, 3.5, 1.66998),
        (-48.31, 2.0, 1.56384),
        (63.04, 5.1, 1.80518),  # 10
        (447.757, d11, None),
        (139.6, 5.2, 1.52),
        (-109.444, 0.2, None),
        (109.0, 4.5, 1.52),
        (-208.886, 0.2, None),  # 15
        (158.1, 6.3, 1.52),
        (-70.59, 2.0, 1.80518),
        (-393.102, d18, None),
        (-116.3, 2.0, 1.713),
        (99.709, 0.963, None),  # 20
        (33.76, 5.2, 1.56732),
        (82.393, 54.7, None),
        (-20.4, 2.3, 1.76684),
        (-33.267, 0.2, None),
        (75.25, 5.2, 1.51823),  # 25
        (-124.176, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4189213A/example-3")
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
