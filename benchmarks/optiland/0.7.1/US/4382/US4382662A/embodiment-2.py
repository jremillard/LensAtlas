"""Camera lens, 10 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (412.3, 14.8, 1.6935),  # 1
    (1754.24, 0.4, None),
    (124.08, 7.0, 1.5168),
    (50.79, 23.62, None),
    (116.17, 10.07, 1.5168),  # 5
    (55.77, 16.4, None),
    (401.89, 50.3, 1.8075),
    (-486.7, 10.71, None),
    (194.98, 9.18, 1.8052),
    (343.6, 10.15, None),  # 10
    (539.68, 18.2, 1.7883),
    (-110.7, 0.5, None),
    (-186.42, 7.7, 1.8052),
    (137.97, 7.34, None),
    (-427.68, 4.31, 1.8052),  # 15
    (1516.58, 13.51, 1.7725),
    (-114.41, 0.4, None),
    (1139.17, 13.5, 1.6968),
    (-188.76, 151.8145, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4382662A/embodiment-2")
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
