"""Camera lens, 9 elements, 100 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (61.8532, 7.5747, 1.6968),  # 1
    (532.6931, 0.1667, None),
    (41.0347, 14.3074, 1.72916),
    (67.1244, 1.5356, None),
    (107.3643, 3.7992, 1.7552),  # 5
    (26.5468, 11.111, None),
    (INF, 8.4444, None),
    (-40.6335, 2.1034, 1.59551),
    (-196.7001, 1.2222, None),
    (-210.213, 6.5243, 1.7725),  # 10
    (-75.2851, 0.1667, None),
    (94.4283, 4.4446, 1.7725),
    (-145.0659, 1.1446, None),
    (-1186.8929, 1.3334, 1.51112),
    (59.0557, 1.5361, None),  # 15
    (122.7515, 2.9908, 1.5927),
    (83.3012, 2.2733, None),
    (106.2897, 8.9957, 1.62041),
    (-103.6011, 43.496248, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792219A/embodiment-1")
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
