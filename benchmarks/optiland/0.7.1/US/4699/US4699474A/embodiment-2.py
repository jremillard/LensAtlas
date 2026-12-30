"""Zoom lens, 15 elements, 12 to 72 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.6  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (1.158, 24.27, 7.086, 18.19328),
    2: (16.349, 7.396, 8.768, 18.19306),
    3: (25.709, 5.442, 1.363, 18.19331),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (89.746, 2.0, 1.80518),  # 1
        (41.295, 9.8, 1.62041),
        (-336.045, 0.2, None),
        (37.306, 7.3, 1.62041),
        (156.965, d5, None),  # 5
        (153.438, 0.9, 1.755),
        (15.429, 4.43, None),
        (-27.502, 0.75, 1.713),
        (20.91, 3.2, 1.84666),
        (1064.952, d10, None),  # 10
        (-20.479, 0.9, 1.58913),
        (-110.815, d12, None),
        (-65.467, 2.7, 1.58913),
        (-26.181, 0.1, None),
        (115.874, 2.6, 1.58913),  # 15
        (-55.621, 4.24, None),
        (20.258, 4.65, 1.5168),
        (-1102.88, 0.3, None),
        (50.005, 2.2, 1.5168),
        (114.826, 1.43, None),  # 20
        (-53.43, 1.05, 1.80518),
        (525.952, 10.5, None),
        (730.603, 1.1, 1.80518),
        (19.662, 3.9, None),
        (60.358, 3.0, 1.713),  # 25
        (-29.22, 0.12, None),
        (17.401, 2.5, 1.713),
        (35.957, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4699474A/embodiment-2")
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
