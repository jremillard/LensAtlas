"""Camera lens with rear attachment, 8 elements, 148.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (36.242, 7.75, 1.62299),  # 1
    (67.482, 0.25, None),
    (40.812, 6.75, 1.6935),
    (67.275, 3.06, None),
    (-183.915, 2.5, 1.64769),  # 5
    (30.195, 5.75, None),
    (91.52, 6.75, 1.7725),
    (-38.475, 2.5, 1.53172),
    (-221.272, 3.625, None),
    (INF, 5.622, None),  # 10
    (-171.932, 4.3, 1.48749),
    (-35.03, 3.02, None),
    (-34.99, 2.197, 1.7725),
    (334.562, 0.23, None),
    (174.477, 2.813, 1.80518),  # 15
    (-367.497, 83.25409, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4422734A/embodiment-3-with-converter")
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
