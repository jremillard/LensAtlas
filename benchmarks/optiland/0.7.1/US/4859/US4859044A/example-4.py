"""Copying lens, 6 elements, 99.997 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.817, 5.051, 1.72),  # 1
    (232.913, 3.429, None),
    (271.098, 2.132, 1.64769),
    (21.966, 2.016, None),
    (30.122, 2.827, 1.6935),  # 5
    (50.744, 1.298, None),
    (-50.744, 2.827, 1.6935),
    (-30.122, 2.016, None),
    (-21.966, 2.132, 1.64769),
    (-271.098, 3.429, None),  # 10
    (-232.913, 5.051, 1.72),
    (-30.817, 184.386, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4859044A/example-4")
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
