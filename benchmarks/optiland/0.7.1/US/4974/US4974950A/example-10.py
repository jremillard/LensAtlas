"""Telephoto lens, 10 elements, 300 mm, f/5.6. Optiland 0.7.1.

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
    (104.362, 3.28, 1.72916),  # 1
    (237.219, 0.06, None),
    (81.13, 5.86, 1.65844),
    (-224.294, 0.17, None),
    (-226.267, 1.98, 1.72047),  # 5
    (104.506, 81.81, None),
    (118.608, 1.98, 1.755),
    (59.823, 1.34, None),
    (634.826, 2.99, 1.53256),
    (-78.033, 1.54, None),  # 10
    (-84.901, 2.0, 1.755),
    (396.208, 25.32, None),
    (72.492, 3.0, 1.757),
    (-500.0, 1.98, 1.755),
    (192.068, 20.09, None),  # 15
    (-48.235, 1.99, 1.58267),
    (-201.397, 0.09, None),
    (135.6, 2.99, 1.757),
    (-390.113, 101.440451, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974950A/example-10")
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
