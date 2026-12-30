"""Zoom lens, 7 elements, 12.3 to 29.4 mm, f/3 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (30.471, 0.01, 14.54888),
    2: (16.748, 4.375, 14.5483),
    3: (1.6, 15.89, 14.54831),
}


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (31.879, 1.6, 1.713),  # 1
        (12.033, 4.0, None),
        (-82.43, 1.6, 1.713),
        (19.433, 1.2, None),
        (18.2, 3.6, 1.683),  # 5
        (-654.97, d6, None),
        (14.417, 4.3, 1.691),
        (-35.141, 1.6, None),
        (INF, 2.4, None),
        (-11.064, 3.9, 1.7552),  # 10
        (14.203, 1.2, None),
        (26.618, 4.1, 1.7885),
        (-13.586, d13, None),
        (INF, 15.168, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-8")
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
