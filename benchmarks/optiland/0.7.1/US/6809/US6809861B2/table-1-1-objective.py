"""Stereo microscope objective, 6 elements, 75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.48  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-356.6844, 10.0, 1.49267),  # 1
    (-73.9885, 2.0, None),
    (401.3396, 7.0, 1.68884),
    (84.827, 16.0, 1.50157),
    (-131.2216, 3.0, None),  # 5
    (53.5032, 24.709, 1.50158),
    (-53.5032, 6.7, 1.52236),
    (46.6622, 6.0, None),
    (151.0921, 9.0, 1.49268),
    (-151.0921, 20.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809861B2/table-1-1-objective")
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
out["front_focus"] = None  # this program cannot calculate it
print(json.dumps(out))
