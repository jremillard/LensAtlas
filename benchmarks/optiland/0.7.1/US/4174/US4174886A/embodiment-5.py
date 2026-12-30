"""Camera lens, 8 elements, 100 mm, f/1.8. Optiland 0.7.1.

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
    (99.599, 4.13, 1.5699),  # 1
    (45.656, 35.84, None),
    (120.226, 34.94, 1.7883),
    (-59.547, 7.9, 1.571),
    (-1164.245, 0.42, None),  # 5
    (132.776, 7.0, 1.757),
    (141.043, 18.85, None),
    (-83.962, 5.0, 1.7006),
    (161.142, 6.9, None),
    (-142.461, 7.85, 1.7883),  # 10
    (-67.804, 0.42, None),
    (348.652, 3.0, 1.8052),
    (102.967, 13.5, 1.7725),
    (-122.555, 103.257474, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4174886A/embodiment-5")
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
