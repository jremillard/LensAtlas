"""Zoom lens, 14 elements, 28.83 to 131 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d26
    1: (1.0, 19.33, 16.61, 56.93),
    2: (14.92, 11.77, 10.25, 68.19),
    3: (26.31, 6.24, 4.38, 78.01),
    4: (34.52, 1.51, 0.91, 83.26),
}


def rows(d5, d12, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (160.69, 2.5, 1.805),  # 1
        (56.19, 10.27, 1.517),
        (-144.312, 0.2, None),
        (40.25, 4.1, 1.806),
        (69.987, d5, None),  # 5
        (61.0, 1.5, 1.806),
        (15.18, 5.18, None),
        (-40.0, 1.4, 1.773),
        (49.5, 0.2, None),
        (28.0, 7.2, 1.673),  # 10
        (-15.415, 1.2, 1.773),
        (-619.0, d12, None),
        (INF, 1.5, None),
        (63.588, 3.53, 1.697),
        (-42.087, 0.48, None),  # 15
        (-30.682, 1.65, 1.806),
        (-64.5, d17, None),
        (34.42, 4.63, 1.581),
        (-156.8, 0.2, None),
        (114.94, 9.39, 1.517),  # 20
        (-31.69, 1.22, 1.805),
        (34.42, 2.48, None),
        (-88.0, 2.4, 1.806),
        (-38.9, 0.2, None),
        (104.5, 2.86, 1.806),  # 25
        (-140.0, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659188A/table-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
