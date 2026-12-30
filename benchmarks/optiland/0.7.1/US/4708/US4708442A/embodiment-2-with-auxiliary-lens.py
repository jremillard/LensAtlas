"""Photographic lens, 6 elements, 39.33 mm, f/4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (14.9642, 4.0, 1.7725),  # 1
    (36.5739, 1.9, None),
    (-61.4312, 1.5544, 1.78472),
    (23.3202, 2.8475, None),
    (26.109, 3.9374, 1.72343),  # 5
    (-44.2837, 1.0601, None),
    (INF, 2.9611, None),
    (-53.786, 1.8, 1.883),
    (-13.8202, 0.4, None),
    (-14.2392, 0.8, 1.64769),  # 10
    (-77.5956, 1.2752, None),
    (-8.9494, 1.5544, 1.50137),
    (-14.7718, 21.02589, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4708442A/embodiment-2-with-auxiliary-lens")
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
