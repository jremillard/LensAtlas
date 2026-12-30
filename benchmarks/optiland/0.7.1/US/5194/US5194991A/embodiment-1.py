"""Zoom lens, 13 elements, 39.5 to 102.7 mm, f/4.65 to 6.55. Optiland 0.7.1.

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

POSITIONS = {  # d6, d21, d27
    1: (2.55, 18.85, 8.239972),
    2: (17.59, 2.82, 54.64391),
}


def rows(d6, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (115.267, 1.4, 1.834),  # 1
        (28.8331, 0.71, None),
        (28.2651, 3.4, 1.603),
        (102.8707, 0.2, None),
        (29.0721, 3.8, 1.55671),  # 5
        (-339.3697, d6, None),
        (-19.5695, 1.4, 1.795),
        (33.4856, 0.55, None),
        (32.5005, 2.5, 1.78472),
        (-70.3092, 0.5, None),  # 10
        (-97.0891, 1.4, 1.691),
        (-1305.1334, 1.0, None),
        (INF, 1.0, None),
        (-133.7972, 2.25, 1.63636),
        (-18.7647, 0.2, None),  # 15
        (38.5688, 2.5, 1.6223),
        (-44.5886, 0.85, None),
        (-16.5161, 1.25, 1.74),
        (33.1126, 0.24, None),
        (39.7549, 3.25, 1.62299),  # 20
        (-16.546, d21, None),
        (-23.9539, 2.95, 1.7847),
        (-17.3716, 0.86, None),
        (-24.3055, 1.3, 1.72916),
        (-33.183, 2.1, None),  # 25
        (-18.2661, 1.3, 1.72916),
        (-304.9233, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5194991A/embodiment-1")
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
print(json.dumps(out))
