"""Endoscope objective, 7 elements, 1 mm, f/6.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2218, 1.7682),  # 1
    (6.346, 0.213, None),
    (INF, 0.1775, 1.8044),
    (0.596, 0.2662, None),
    (INF, 1.6546, 1.788),  # 5
    (INF, 2.6693, 1.788),
    (-2.2567, 0.0913, None),
    (5.0192, 1.2513, 1.6516),
    (-1.4776, 0.9169, 1.84666),
    (-3.6779, 1.5384, None),  # 10
    (-1.8376, 0.5202, 1.78472),
    (-2.9083, 0.9106, 1.7859),
    (-2.4023, 1.93498, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-28")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
