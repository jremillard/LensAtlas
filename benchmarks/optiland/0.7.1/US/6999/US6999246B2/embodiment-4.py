"""Laser scanning lens, 5 elements, 100 mm, f/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (26.73, 1.92, 1.65412),  # 1
    (16.21, 0.69, None),
    (16.62, 12.04, 1.62041),
    (29.98, 4.47, None),
    (INF, 4.11, None),  # 5
    (-51.56, 1.69, 1.51742),
    (32.18, 10.78, 1.6968),
    (-21.81, 1.02, None),
    (-18.82, 1.94, 1.66672),
    (-48.58, 74.420754, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6999246B2/embodiment-4")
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
