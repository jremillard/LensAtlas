"""US12831106B2/example-1: microscope objective, 7 elements, 100 mm, NA 0.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius, thickness, index
    (17.298, 5.026, 1.456),  # 1
    (-187.183, 0.298, None),
    (20.552, 3.73, 1.43425),
    (-55.78, 1.0, 1.834),
    (796.845, 3.971, None),  # 5
    (-76.703, 1.646, 1.66382),
    (-22.327, 1.0, 1.788),
    (26.025, 19.399, None),
    (-8.657, 1.0, 1.6516),
    (-23.922, 15.409, None),  # 10
    (53.74, 2.661, 1.673),
    (-31.936, 9.09, None),
    (INF, 0.17, 1.52216),
    (INF, -0.08724, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12831106B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
