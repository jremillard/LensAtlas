"""Endoscope objective, 5 elements, 0.88 to 1.04 mm, f/7.83 to 7.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.044  # no value depends on it

POSITIONS = {  # d6, d9, d10
    1: (1.28, 1.31, 0.002221),
    2: (0.47, 2.11, 0.0009786351),
}


def rows(d6, d9, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (5.5556, 0.2222, 1.883),  # 1
        (0.4912, 0.4202, None),
        (1.2694, 0.8628, 1.84666),
        (1.1962, 0.0556, None),
        (4.4257, 0.2778, 1.7725),  # 5
        (-0.8038, d6, None),
        (-7.4387, 0.1667, 1.84666),
        (2.1819, 0.7778, 1.72916),
        (-1.5714, d9, None),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6582362B2/embodiment-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
