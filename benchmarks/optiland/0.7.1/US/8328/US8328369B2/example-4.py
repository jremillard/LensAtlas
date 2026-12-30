"""Projection zoom lens, 14 elements, 1 to 1.33 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16, d24, d30
    1: (0.781, 0.345, 0.381, 0.031, 0.156, -0.01069937),
    2: (0.659, 0.307, 0.298, 0.148, 0.28, -0.01198715),
    3: (0.455, 0.156, 0.167, 0.436, 0.475, -0.01402579),
}


def rows(d6, d11, d14, d16, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (3.076, 0.382, 1.713),  # 1
        (21.403, 0.078, None),
        (2.927, 0.086, 1.5891),
        (1.035, 0.457, None),
        (-3.109, 0.07, 1.7432),  # 5
        (1.615, d6, None),
        (-2.215, 0.07, 1.8052),
        (1.673, 0.484, 1.8061),
        (-2.168, 0.007, None),
        (2.582, 0.319, 1.8052),  # 10
        (-5.074, d11, None),
        (1.873, 0.427, 1.5163),
        (-1.533, 0.063, 1.7432),
        (1.659, d14, None),
        (1.727, 0.363, 1.497),  # 15
        (-1.858, d16, None),
        (INF, 0.313, None),
        (1.418, 0.047, 1.5163),
        (0.864, 0.241, None),
        (-0.637, 0.047, 1.8061),  # 20
        (4.541, 0.322, 1.497),
        (-0.852, 0.006, None),
        (13.758, 0.337, 1.497),
        (-1.222, d24, None),
        (2.737, 0.273, 1.713),  # 25
        (-4.776, 0.493, None),
        (INF, 0.98, 1.5163),
        (INF, 0.141, None),
        (INF, 0.094, 1.4875),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8328369B2/example-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
