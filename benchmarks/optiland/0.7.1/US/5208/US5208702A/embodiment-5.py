"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.19, 1.883),  # 1
    (0.4434, 0.3463, None),
    (1.9976, 0.5313, 1.816),
    (-0.8853, 0.0507, None),
    (INF, 0.3322, None),  # 5
    (INF, 0.6332, 1.52),
    (INF, 0.1544, None),
    (4.1812, 0.5566, 1.65844),
    (-0.5992, 0.1562, 1.84666),
    (-3.0162, 0.7576, None),  # 10
    (1.988, 0.3377, 1.72916),
    (INF, 0.6332, 1.54814),
    (INF, 0.1688, 1.52287),
    (INF, -0.14431, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5208702A/embodiment-5")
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
