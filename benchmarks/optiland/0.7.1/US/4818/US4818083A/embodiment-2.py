"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d24, d28
    1: (1.0, 30.645, 25.803, 3.0, 6.744537),
    2: (18.851, 12.794, 21.561, 7.242, 6.744368),
    3: (30.454, 1.192, 24.164, 4.638, 6.744677),
}


def rows(d6, d11, d18, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (135.4596, 1.5, 1.80518),  # 1
        (53.4855, 0.4, None),
        (57.1682, 8.5, 1.60311),
        (-156.9705, 0.15, None),
        (36.1375, 5.5, 1.60311),  # 5
        (113.9903, d6, None),
        (47.6409, 1.0, 1.834),
        (13.4748, 6.0, None),
        (-17.1192, 1.0, 1.697),
        (19.7618, 4.0, 1.84666),  # 10
        (-82.2933, d11, None),
        (-303.184, 2.7, 1.7725),
        (-50.3064, 1.0, None),
        (INF, 3.0, None),
        (38.9098, 4.0, 1.6968),  # 15
        (-343.4102, 1.6, None),
        (-56.3115, 1.1, 1.84666),
        (-274.689, d18, None),
        (-838.5286, 1.2, 1.84666),
        (33.5553, 0.35, None),  # 20
        (40.3991, 5.3, 1.6968),
        (-40.8461, 0.15, None),
        (26.1082, 4.1, 1.6968),
        (200.0303, d24, None),
        (INF, 14.0, 1.51633),  # 25
        (INF, 1.0, None),
        (INF, 6.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818083A/embodiment-2")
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
