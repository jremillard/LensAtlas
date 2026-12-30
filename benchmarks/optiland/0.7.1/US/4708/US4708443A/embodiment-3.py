"""Zoom lens, 15 elements, 36 to 130 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d28
    1: (1.5, 20.51, 10.67, 47.81678),
    2: (17.859, 7.37, 4.946, 66.62762),
    3: (24.61, 0.8, 3.9, 74.22037),
}


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (181.2737, 2.31, 1.80518),  # 1
        (45.4961, 7.05, 1.54771),
        (-369.7884, 0.1, None),
        (47.6507, 4.59, 1.7859),
        (423.1766, d5, None),  # 5
        (-829.0248, 1.35, 1.72916),
        (18.2024, 4.4501, None),
        (-315.95, 1.1, 1.7725),
        (26.638, 3.39, 1.80518),
        (1025.3081, 1.5294, None),  # 10
        (-44.4509, 1.0, 1.72916),
        (230.765, 0.1, None),
        (36.341, 1.89, 1.84666),
        (66.4838, d14, None),
        (40.074, 4.421, 1.58913),  # 15
        (-43.6958, 0.1, None),
        (41.0508, 3.155, 1.53172),
        (461.777, 2.1713, None),
        (-37.0252, 1.0, 1.80518),
        (496.194, d20, None),  # 20
        (37.7635, 8.5087, 1.58913),
        (-37.7635, 5.1047, None),
        (-25.396, 1.0, 1.8044),
        (41.2554, 2.1326, None),
        (-242.2221, 3.2, 1.57501),  # 25
        (-28.495, 0.1, None),
        (66.899, 3.4825, 1.51821),
        (-95.257, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4708443A/embodiment-3")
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
