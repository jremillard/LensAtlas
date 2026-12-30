"""Color-corrected copying lens (apochromat), 6 elements, 100.01 mm, f/7.6, magnification 1, f/7.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 185.485  # of the object

ROWS = [  # radius, thickness, index
    (32.362, 6.5, 1.6779),  # 1
    (-63.984, 0.22, None),
    (-61.932, 1.73, 1.6134),
    (18.206, 0.13, None),
    (19.769, 2.36, 1.6935),  # 5
    (34.59, 6.9, None),
    (-35.243, 2.36, 1.717),
    (-23.313, 0.13, None),
    (-19.627, 1.73, 1.6134),
    (49.149, 0.22, None),  # 10
    (52.678, 6.5, 1.6779),
    (-28.893, 189.0889, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4955701A/embodiment-8")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
