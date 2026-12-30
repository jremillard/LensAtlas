"""Camera lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (416.01, 14.0, 1.6935),  # 1
    (1858.46, 0.4, None),
    (116.58, 6.8, 1.5182),
    (50.46, 24.07, None),
    (111.94, 6.48, 1.5182),  # 5
    (56.91, 18.08, None),
    (497.66, 47.54, 1.8052),
    (-909.71, 10.5, None),
    (189.68, 9.0, 1.8052),
    (300.52, 10.0, None),  # 10
    (230.5, 18.5, 1.807),
    (-118.65, 1.0, None),
    (-154.24, 8.1, 1.8052),
    (132.2, 8.84, None),
    (-254.24, 8.2, 1.6968),  # 15
    (-111.88, 0.4, None),
    (-354.22, 4.4, 1.8052),
    (1016.63, 13.0, 1.7725),
    (-150.77, 0.4, None),
    (-2201.97, 10.2, 1.6968),  # 20
    (-203.79, 151.942506, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4382662A/embodiment-4")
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
