"""Zoom lens, 6 elements, 10.25 to 19.6 mm, f/2.86 to 3.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (17.851, 0.01, 12.48383),
    2: (9.344, 2.753, 12.48327),
    3: (2.7, 6.849, 12.48277),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (52.347, 1.4, 1.713),  # 1
        (9.495, 2.1, None),
        (9.67, 2.6, 1.80518),
        (10.806, d4, None),
        (INF, 1.0, None),  # 5
        (11.244, 2.9, 1.781),
        (-28.42, 1.6, None),
        (-10.653, 2.7, 1.7552),
        (9.541, 1.0, None),
        (18.038, 3.6, 1.7725),  # 10
        (-10.627, d11, None),
        (INF, 7.6, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-1")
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
