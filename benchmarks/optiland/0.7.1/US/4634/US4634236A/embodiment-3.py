"""Zoom lens for a 35 mm camera, 10 elements, 35.9 to 102.8 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d19
    1: (0.75, 32.26, 3.49, 44.9281),
    2: (8.41, 21.28, 15.47, 43.9232),
    3: (30.18, 1.49, 34.26, 44.92),
}


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (76.442, 1.5, 1.80518),  # 1
        (45.872, 5.56, 1.816),
        (433.366, d3, None),
        (163.377, 1.2, 1.863),
        (19.184, 6.4, None),  # 5
        (-60.424, 1.4, 1.618),
        (167.764, 0.1, None),
        (34.436, 3.8, 1.76182),
        (1325.9, d9, None),
        (33.066, 3.74, 1.757),  # 10
        (327.361, 4.37, None),
        (24.128, 3.74, 1.6968),
        (64.83, 1.87, None),
        (-147.772, 3.74, 1.84666),
        (21.269, 2.49, None),  # 15
        (104.115, 3.12, 1.62588),
        (-36.988, d17, None),
        (42.771, 3.12, 1.62588),
        (66.606, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634236A/embodiment-3")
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
