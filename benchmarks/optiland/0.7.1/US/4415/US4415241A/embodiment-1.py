"""Reproduction lens, 4 elements, 100 mm, f/4.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (INF, 13.158, 1.51633),  # 1
    (INF, 1039.145, None),
    (39.474, 9.211, 1.7725),
    (394.832, 6.711, None),
    (-97.368, 5.395, 1.71736),  # 5
    (34.697, 7.369, None),
    (-788.105, 2.632, 1.58144),
    (47.368, 8.158, 1.83481),
    (-66.426, 84.174, None),
    (INF, 1.316, 1.7725),  # 10
    (INF, 2.53478, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4415241A/embodiment-1")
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
out["magnification"] = None  # this program cannot calculate it
print(json.dumps(out))
