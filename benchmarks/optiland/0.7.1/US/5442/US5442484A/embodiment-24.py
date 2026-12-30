"""Projection television lens with gap for a mirror, 41.09 mm F/4.5, embodiment 24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (230.79216, 25.38, 1.6968),  # 1
    (2311.34846, 0.1, None),
    (256.97749, 2.4, 1.61293),
    (70.07194, 16.36, None),
    (375.71609, 2.4, 1.63854),  # 5
    (52.65455, 88.23, None),
    (479.9176, 50.0, 1.80518),
    (-125.41794, 1.64, None),
    (INF, 64.29, None),
    (-101.85108, 13.84, 1.80518),  # 10
    (85.33577, 22.52, 1.734),
    (-91.14216, 0.1, None),
    (1107.96055, 7.29, 1.6935),
    (-250.34875, 0.33, None),
    (162.38709, 24.48, 1.6935),  # 15
    (-7552.93986, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.43764, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-24")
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
