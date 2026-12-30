"""Lithography lens for 436 nm, NA 0.18, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.436  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (427.197, 15.0, 1.57082),  # 1
    (147.578, 19.888, 1.62364),
    (INF, 3.75, None),
    (156.4, 15.0, 1.62364),
    (95.679, 23.118, None),  # 5
    (-103.846, 15.0, 1.61529),
    (-90.413, 9.643, None),
    (-83.274, 27.219, 1.59953),
    (426.489, 43.157, 1.52613),
    (-159.199, 44.347, None),  # 10
    (825.646, 22.442, 1.63619),
    (-282.36, 1.25, None),
    (227.045, 31.218, 1.61529),
    (-749.008, 43.166, None),
    (184.718, 30.14, 1.52613),  # 15
    (-227.718, 15.0, 1.66362),
    (132.563, 121.146, None),
    (-101.157, 15.0, 1.58406),
    (875.0, 8.592, None),
    (-475.291, 20.0, 1.71221),  # 20
    (-214.958, 1.25, None),
    (167.754, 33.383, 1.54529),
    (-449.144, 1.25, None),
    (490.443, 21.25, 1.71221),
    (-847.568, 1.25, None),  # 25
    (269.443, 20.0, 1.71221),
    (INF, 7.338, None),
    (-386.59, 15.0, 1.52613),
    (875.0, 11.61, None),
    (-208.684, 12.5, 1.52613),  # 30
    (INF, 15.0, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260832A/example-2")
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
