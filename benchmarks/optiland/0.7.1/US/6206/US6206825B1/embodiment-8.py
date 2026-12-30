"""Endoscope objective, 5 elements, 0.825 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.041  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0916, 1.51633),  # 1
    (0.4946, 0.2108, None),
    (0.9964, 0.2199, 1.78472),
    (INF, 0.1983, None),
    (INF, 0.0916, 1.51633),  # 5
    (INF, 0.0458, None),
    (-3.2009, 0.0687, 1.78472),
    (0.5537, 0.3551, 1.6968),
    (-0.9075, 0.2978, None),
    (1.2448, 0.9576, 1.72916),  # 10
    (INF, 0.1833, 1.54814),
    (INF, 0.3666, 1.514),
    (INF, 0.1718, 1.497),
    (INF, 0.0424, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6206825B1/embodiment-8")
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
