"""Endoscope objective, 9 elements, 1 mm, f/3.769. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.611, 1.883),  # 1
    (1.7735, 0.7027, None),
    (INF, 0.8554, None),
    (-4.9355, 0.5652, 1.883),
    (6.8999, 0.1375, None),  # 5
    (INF, 0.2139, None),
    (INF, 0.6568, 1.92286),
    (-4.3352, 0.2291, None),
    (-7.28027, 1.222, 1.883),
    (-9.26913, 0.1375, None),  # 10
    (INF, 0.9165, 1.518),
    (INF, 0.0458, None),
    (INF, 0.9013, None),
    (INF, 0.0458, None),
    (INF, 1.1915, 1.69895),  # 15
    (-1.6925, 0.3819, 1.883),
    (INF, 0.0458, None),
    (INF, 0.0, None),
    (INF, 0.9318, 1.48749),
    (-2.5754, 0.0153, None),  # 20
    (INF, 0.0611, None),
    (5.2685, 1.054, 1.48749),
    (-1.8987, 0.4583, 1.92286),
    (-2.9955, 0.8821, None),
    (INF, 0.0458, None),  # 25
    (INF, 0.0504, 1.53),
    (INF, 1.5489, 1.72916),
    (INF, 0.0215, 1.51),
    (INF, 3.8647, 1.72916),
    (INF, 1.2474, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459443B2/example-8-normal")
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
