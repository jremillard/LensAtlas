"""Camera lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (346.939, 16.61, 1.67025),  # 1
    (1632.653, 0.78, None),
    (193.878, 15.84, 1.77279),
    (60.943, 13.27, None),
    (120.408, 5.14, 1.6968),  # 5
    (60.31, 14.65, None),
    (239.559, 27.71, 1.66755),
    (-2487.845, 0.41, None),
    (152.959, 4.37, 1.6968),
    (91.073, 8.49, None),  # 10
    (121.633, 29.39, 1.7495),
    (-906.759, 10.49, None),
    (-1791.461, 15.84, 1.56384),
    (-90.808, 18.61, None),
    (-112.057, 9.51, 1.74443),  # 15
    (-91.073, 3.18, 1.80518),
    (220.816, 5.55, None),
    (-676.045, 13.47, 1.7443),
    (-87.347, 0.41, None),
    (808.163, 14.65, 1.6968),  # 20
    (-190.857, 157.468667, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4163603A/embodiment-i")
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
