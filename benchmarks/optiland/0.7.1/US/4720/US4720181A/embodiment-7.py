"""Zoom lens, 15 elements, 11.25 to 65 mm, f/1.23 to 1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.56  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (1.2, 30.219, 2.605, 7.66064),
    2: (16.875, 11.949, 5.2, 7.649447),
    3: (28.324, 3.5, 2.2, 7.571162),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (162.613, 2.0, 1.80518),  # 1
        (46.557, 9.3, 1.6918),
        (-160.769, 0.1, None),
        (40.6, 5.4, 1.691),
        (120.128, d5, None),  # 5
        (363.669, 1.0, 1.7725),
        (17.144, 4.45, None),
        (-21.412, 1.0, 1.691),
        (18.524, 4.0, 1.80518),
        (-686.341, d10, None),  # 10
        (-26.942, 1.0, 1.77551),
        (-208.243, d12, None),
        (-477.327, 4.2, 1.691),
        (-30.266, 0.1, None),
        (72.735, 4.2, 1.691),  # 15
        (-72.735, 2.5, None),
        (INF, 7.0, None),
        (36.015, 4.3, 1.691),
        (-2984.094, 3.8, None),
        (-27.206, 1.3, 1.80518),  # 20
        (-145.916, 9.9, None),
        (54.202, 4.6, 1.691),
        (-43.54, 0.1, None),
        (24.771, 1.2, 1.80518),
        (14.522, 3.0, None),  # 25
        (27.815, 3.7, 1.691),
        (-158.588, 8.0, None),
        (INF, 5.0, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4720181A/embodiment-7")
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
