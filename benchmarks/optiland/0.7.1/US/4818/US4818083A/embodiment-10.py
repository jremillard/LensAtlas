"""Zoom lens, 11 elements, 12 to 72 mm, f/1.2 to 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d24
    1: (1.0, 36.591, 24.419, 3.915, 6.295594),
    2: (21.561, 16.03, 21.834, 6.499, 6.295937),
    3: (36.591, 1.0, 25.333, 3.0, 6.295404),
}


def rows(d5, d10, d15, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (146.6769, 1.5, 1.80518),  # 1
        (59.8399, 9.9, 1.60311),
        (-158.8523, 0.15, None),
        (44.0533, 5.2, 1.6968),
        (89.2553, d5, None),  # 5
        (74.93, 1.0, 1.834),
        (18.2563, 6.3, None),
        (-22.3794, 1.0, 1.6779),
        (28.214, 4.0, 1.84666),
        (-121.1135, d10, None),  # 10
        (151.6487, 4.2, 1.834),
        (-36.0357, 1.0, None),
        (-25.4309, 1.2, 1.84666),
        (-50.7361, 1.6, None),
        (INF, d15, None),  # 15
        (265.2715, 3.9, 1.7725),
        (-43.6405, 0.15, None),
        (37.655, 7.2, 1.6968),
        (-29.0405, 1.2, 1.84666),
        (-4474.8116, d20, None),  # 20
        (INF, 14.0, 1.51633),
        (INF, 1.0, None),
        (INF, 6.0, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-10")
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
