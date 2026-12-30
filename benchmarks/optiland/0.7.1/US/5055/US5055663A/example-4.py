"""Laser scanning lens, 6 elements, 152.026 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.488  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-51.0, 13.0, 1.80593),  # 1
    (-71.978, 1.0, None),
    (-90.308, 19.098, 1.80593),
    (-77.208, 1.5, None),
    (-319.851, 40.0, 1.80593),  # 5
    (-224.307, 1.5, None),
    (8828.94, 15.645, 1.80593),
    (-522.128, 1.5, None),
    (377.329, 20.52, 1.80593),
    (1334.778, 46.667, None),  # 10
    (116.659, 30.432, 1.80593),
    (106.346, 116.440831, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5055663A/example-4")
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
