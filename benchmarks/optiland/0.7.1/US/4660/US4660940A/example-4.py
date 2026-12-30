"""Camera lens, 9 elements, 100 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (692.817, 9.686, 1.51633),  # 1
    (-9937.903, 0.432, None),
    (109.381, 5.394, 1.834),
    (48.797, 13.61, None),
    (95.592, 4.315, 1.51823),  # 5
    (45.047, 16.851, None),
    (-1945.009, 4.315, 1.51633),
    (72.837, 8.095, None),
    (172.095, 17.261, 1.68893),
    (-231.701, 0.647, None),  # 10
    (86.612, 46.717, 1.51633),
    (-76.792, 20.014, None),
    (885.867, 15.559, 1.6968),
    (-38.309, 3.236, 1.834),
    (114.318, 2.035, None),  # 15
    (-3540.812, 6.551, 1.6968),
    (-68.71, 159.658818, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4660940A/example-4")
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
