"""Zoom lens, 9 elements, 4.79 to 10.6 mm, f/1.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d21
    1: (18.24, 1.2, 4.787053),
    2: (6.63, 3.71, 4.789449),
    3: (1.23, 6.31, 4.786135),
}


def rows(d4, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (80.33, 1.06, 1.62041),  # 1
        (15.92, 3.55, None),
        (-111.71, 1.0, 1.61272),
        (23.88, d4, None),
        (38.92, 2.56, 1.80518),  # 5
        (-20.58, 0.92, None),
        (-10.93, 1.18, 1.80518),
        (29.97, 1.45, None),
        (71.64, 3.93, 1.816),
        (-12.48, 0.1, None),  # 10
        (13.15, 2.3, 1.83481),
        (35.4, d12, None),
        (INF, 1.5, None),
        (-16.39, 2.56, 1.7552),
        (11.02, 1.18, None),  # 15
        (22.29, 3.1, 1.713),
        (-12.06, 0.1, None),
        (14.22, 2.02, 1.5168),
        (-151.52, 0.0, None),
        (INF, 5.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6396642B2/embodiment-4")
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
