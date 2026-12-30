"""Projection television lens with gap for a mirror, 23.83 mm F/4.5, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (142.84549, 8.9, 1.6998),  # 1
    (2664.39249, 0.1, None),
    (142.87467, 3.0, 1.61686),
    (30.66992, 7.58, None),
    (92.27039, 3.0, 1.64129),  # 5
    (29.69118, 47.65, None),
    (555.51124, 21.91, 1.81264),
    (-67.07983, 44.63, None),
    (-100.21012, 2.57, 1.81264),
    (42.13455, 13.71, 1.73234),  # 10
    (-63.35782, 0.1, None),
    (410.78378, 4.96, 1.6998),
    (-132.22409, 0.1, None),
    (118.11951, 7.84, 1.6998),
    (INF, 5.0, None),  # 15
    (INF, 51.0, 1.51872),
    (INF, 10.9728, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-4")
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
