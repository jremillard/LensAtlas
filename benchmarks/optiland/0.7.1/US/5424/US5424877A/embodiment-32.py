"""Endoscope objective, 7 elements, 1 mm, f/6.84. Optiland 0.7.1.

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
    (INF, 0.2283, 1.7682),  # 1
    (3.0167, 0.2192, None),
    (INF, 0.1826, 1.788),
    (0.6201, 0.274, None),
    (INF, 3.0587, 1.788),  # 5
    (INF, 1.3915, 1.788),
    (-1.8673, 0.1651, None),
    (2.4066, 1.3699, 1.62041),
    (-1.2264, 0.4566, 1.78472),
    (1.8035, 1.065, None),  # 10
    (4.6779, 2.0695, 1.6727),
    (INF, 1.0406, 1.713),
    (-3.7547, 1.80996, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-32")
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
