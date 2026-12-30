"""Lithography lens, 1:1, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (164.85, 4.22, 1.50526),  # 1
    (431.24, 0.12, None),
    (58.5, 4.22, 1.50526),
    (431.24, 0.12, None),
    (30.22, 2.41, 1.56508),  # 5
    (19.9, 12.67, 1.57899),
    (105.55, 1.8, 1.54221),
    (19.66, 28.0, None),
    (-19.66, 1.8, 1.54221),
    (-105.55, 12.67, 1.57899),  # 10
    (-19.9, 2.41, 1.56508),
    (-30.22, 0.12, None),
    (-431.24, 4.22, 1.50526),
    (-58.5, 0.12, None),
    (-431.24, 4.22, 1.50526),  # 15
    (-165.85, 137.188, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5159496A/embodiment-9")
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
