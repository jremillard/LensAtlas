"""Zoom lens, 18 elements, 16 to 192 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d15, d18, d33
    1: (4.9, 63.64, 2.16, 39.45007),
    2: (47.62, 10.12, 12.97, 39.44951),
    3: (68.41, 0.13, 2.16, 39.69873),
}


def rows(d8, d15, d18, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (228.568, 12.0, 1.62041),  # 1
        (-337.332, 0.2, None),
        (185.586, 10.5, 1.62041),
        (-2299.385, 3.5, None),
        (-265.738, 3.5, 1.80518),  # 5
        (272.548, 0.2, None),
        (95.394, 13.0, 1.62041),
        (INF, d8, None),
        (-155.89, 1.0, 1.8044),
        (38.198, 6.0, None),  # 10
        (229.737, 1.0, 1.8044),
        (28.44, 5.8, None),
        (-78.1, 1.0, 1.51633),
        (24.282, 4.0, 1.78472),
        (749.063, d15, None),  # 15
        (-37.564, 1.1, 1.51823),
        (29.822, 2.8, 1.54072),
        (INF, d18, None),
        (264.493, 3.2, 1.48749),
        (-48.649, 0.2, None),  # 20
        (85.125, 2.8, 1.48749),
        (-218.244, 0.432, None),
        (92.597, 3.0, 1.47069),
        (-1883.862, 0.4, None),
        (34.572, 7.0, 1.47069),  # 25
        (-51.651, 2.0, 1.8061),
        (120.011, 17.0, None),
        (88.087, 2.0, 1.80518),
        (33.076, 3.0, None),
        (152.63, 5.0, 1.47069),  # 30
        (-45.103, 0.3, None),
        (32.127, 5.0, 1.47069),
        (-560.551, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4113356A/embodiment-7")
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
