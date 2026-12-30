"""Endoscope objective, 7 elements, 0.96 mm, f/5.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2854, 1.883),  # 1
    (0.6261, 0.3777, None),
    (INF, 0.1924, 1.51399),
    (INF, 0.0103, None),
    (3.6661, 1.3155, 1.7725),  # 5
    (-1.2411, 0.0621, None),
    (INF, 0.0, None),
    (INF, 0.0944, 1.74),
    (INF, 0.0312, 1.524),
    (-5.3843, 0.2361, 1.56384),  # 10
    (5.3843, 0.0312, 1.524),
    (INF, 0.0944, 1.74),
    (INF, 0.0504, None),
    (INF, 0.1924, 1.51399),
    (INF, 0.049, None),  # 15
    (3.5817, 0.8067, 1.6968),
    (-0.7899, 0.1737, 1.84666),
    (-3.1151, 0.8206, None),
    (INF, 0.6205, 1.51633),
    (INF, 0.7757, 1.52287),  # 20
    (INF, 3.2016e-06, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6582362B2/embodiment-2")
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
