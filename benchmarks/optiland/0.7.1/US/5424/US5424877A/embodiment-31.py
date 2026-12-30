"""Endoscope objective, 7 elements, 1 mm, f/6.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2388, 1.7682),  # 1
    (3.945, 0.2292, None),
    (INF, 0.191, 1.788),
    (0.7274, 0.2865, None),
    (INF, 1.7849, 1.788),  # 5
    (INF, 2.8693, 1.788),
    (-2.1274, 0.0949, None),
    (13.2749, 1.3362, 1.62041),
    (-1.6254, 0.4767, 1.84666),
    (-6.6415, 1.106, None),  # 10
    (12.108, 2.234, 1.72825),
    (INF, 1.1643, 1.7725),
    (-11.7235, 1.89447, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-31")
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
