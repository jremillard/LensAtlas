"""Reproduction lens, 8 elements, 49.49 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (24.387, 4.14, 1.80642),  # 1
    (77.965, 0.18, None),
    (14.93, 4.79, 1.66103),
    (113.734, 1.5, 1.76859),
    (10.35, 5.96, None),  # 5
    (INF, 2.86, 1.81675),
    (-10.722, 1.23, 1.81265),
    (INF, 8.17, None),
    (-13.012, 1.5, 1.69417),
    (-73.798, 4.48, 1.77621),  # 10
    (-17.645, 0.1, None),
    (393.426, 4.66, 1.68082),
    (-37.418, 29.79499, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5568325A/embodiment-3")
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
