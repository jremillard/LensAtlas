"""Microscope objective for the lowest powers, 1x, NA 0.05, with an auxiliary lens behind the revolver. Optiland 0.7.1.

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
    (-71.514, 17.0, 1.796681),  # 1
    (-55.691, 0.2, None),
    (28.108, 16.0, 1.60311),
    (-42.967, 2.5, 1.671629),
    (-213.923, 6.3, None),  # 5
    (-54.121, 2.4, 1.651599),
    (21.196, 110.4, None),
    (-280.994, 4.0, 1.6172),
    (-32.369, 2.0, 1.75692),
    (-56.067, 1212397.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366398B1/table-4")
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
