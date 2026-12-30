"""Telephoto lens, 5 elements, 249.9 mm, f/5. Optiland 0.7.1.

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
    (95.3, 5.2, 1.51633),  # 1
    (2673.19, 0.4, None),
    (124.79, 6.0, 1.497),
    (-186.65, 10.0, None),
    (-130.1, 2.6, 1.60311),  # 5
    (-1762.81, 11.35, None),
    (-902.55, 2.0, 1.64769),
    (108.72, 44.4, None),
    (INF, 1.6, 1.51633),
    (INF, 3.3, 1.4165),  # 10
    (INF, 1.6, 1.51633),
    (INF, 20.0, None),
    (INF, 120.0, 1.56883),
    (INF, 40.25, None),
    (27.16, 6.0, 1.62299),  # 15
    (30.9, 18.909583, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5661597A/embodiment-1")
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
