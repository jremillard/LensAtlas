"""Reproduction lens, 8 elements, 100 mm, f/5.6. Optiland 0.7.1.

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
    (23.285, 7.972, 1.69091),  # 1
    (-217.425, 1.812, 1.61595),
    (17.394, 1.051, None),
    (26.816, 2.682, 1.51871),
    (12.901, 5.001, 1.48749),  # 5
    (46.384, 6.378, None),
    (-46.384, 5.001, 1.48749),
    (-12.901, 2.682, 1.51871),
    (-26.816, 1.051, None),
    (-17.394, 1.812, 1.61595),  # 10
    (217.425, 7.972, 1.69091),
    (-23.285, 177.1868, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3941457A/example-1")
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
