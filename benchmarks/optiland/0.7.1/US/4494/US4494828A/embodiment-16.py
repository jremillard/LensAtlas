"""Zoom lens, 15 elements, 35.9 to 145 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d28
    1: (0.8, 22.433, 11.0, 52.93503),
    2: (16.796, 11.598, 5.839, 68.93302),
    3: (31.265, 1.0, 1.968, 83.40699),
}


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (148.29, 2.0, 1.80518),  # 1
        (54.945, 7.0, 1.618),
        (7330.3, 0.15, None),
        (57.5, 5.0, 1.7725),
        (270.33, d5, None),  # 5
        (144.209, 1.2, 1.7725),
        (17.446, 5.8, None),
        (-82.399, 2.8, 1.80518),
        (-28.571, 1.1, 1.7725),
        (71.18, 0.1, None),  # 10
        (31.16, 2.2, 1.80518),
        (105.637, 2.9, None),
        (-29.791, 1.1, 1.5168),
        (-59.361, d14, None),
        (73.655, 2.5, 1.52133),  # 15
        (-74.723, 0.142, None),
        (46.59, 3.5, 1.5168),
        (-53.564, 0.4, None),
        (-44.323, 1.2, 1.80518),
        (-578.288, d20, None),  # 20
        (28.336, 4.889, 1.58267),
        (-78.124, 5.64, None),
        (-46.293, 2.637, 1.834),
        (27.351, 2.142, None),
        (11270.14, 3.052, 1.5168),  # 25
        (-30.077, 0.142, None),
        (51.849, 3.0, 1.5168),
        (-688.861, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4494828A/embodiment-16")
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
