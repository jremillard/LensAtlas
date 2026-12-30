"""Microscope objective, 7 elements, 392.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (55.364, 7.5, 1.796681),  # 1
    (299.253, 0.2, None),
    (58.487, 9.0, 1.787971),
    (-1000.58, 3.0, 1.75692),
    (63.39, 25.1, None),  # 5
    (-74.523, 2.0, 1.651599),
    (13.54, 4.6, 1.804581),
    (18.3, 118.8, None),
    (-280.994, 4.0, 1.6172),
    (-32.369, 2.0, 1.75692),  # 10
    (-56.067, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366398B1/table-3")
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
out["object"] = None  # this program cannot calculate it
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
