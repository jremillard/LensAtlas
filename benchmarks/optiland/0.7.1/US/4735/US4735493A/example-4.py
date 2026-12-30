"""Zoom lens, 11 elements, 100 to 186.9 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d20
    1: (54.173, 34.783, 145.631949),
    2: (20.822, 13.164, 190.311292),
    3: (4.857, 4.576, 231.167017),
}


def rows(d8, d11, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (313.988, 10.85, 1.72342),  # 1
        (1013.132, 0.39, None),
        (263.21, 5.2, 1.834),
        (62.651, 26.32, None),
        (-517.443, 4.82, 1.7725),  # 5
        (106.728, 7.5, None),
        (103.478, 14.59, 1.84666),
        (621.81, d8, None),
        (273.876, 14.47, 1.691),
        (-88.399, 5.22, 1.76182),  # 10
        (-251.918, d11, None),
        (70.302, 19.31, 1.72916),
        (769.139, 14.89, None),
        (-124.708, 3.85, 1.62041),
        (93.761, 2.1, None),  # 15
        (394.762, 4.45, 1.834),
        (57.395, 12.24, 1.48749),
        (-67.47, 0.19, None),
        (302.729, 4.78, 1.6516),
        (-15917.5, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735493A/example-4")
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
