"""Endoscope objective, 5 elements, 2.738 mm, f/8.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.14  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.7, 1.7692),  # 1
    (INF, 0.2, None),
    (INF, 0.4, 1.883),
    (1.073, 0.84, None),
    (2.406, 0.84, 1.7725),  # 5
    (-2.406, 0.38, None),
    (INF, 0.4, 1.52287),
    (INF, 0.76, None),
    (INF, 0.93, 1.51633),
    (-1.073, 0.3, 1.84666),  # 10
    (-3.127, 2.17, None),
    (5.625, 1.0, 1.883),
    (INF, 1.0, 1.494),
    (INF, 0.7, 1.7682),
    (INF, 0.5, 1.48749),  # 15
    (INF, -0.163753, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6905462B1/example-7")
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
