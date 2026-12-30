"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/9, magnification 1, f/9. Optiland 0.7.1.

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
DISTANCE = 185.746  # of the object

ROWS = [  # radius, thickness, index
    (23.84, 4.46, 1.717),  # 1
    (-133.188, 0.39, None),
    (-111.538, 0.6, 1.65412),
    (18.51, 0.496708, None),
    (25.228, 1.57, 1.744),  # 5
    (35.194, 12.92, None),
    (-35.194, 1.57, 1.744),
    (-25.228, 0.496708, None),
    (-18.51, 0.6, 1.65412),
    (111.538, 0.39, None),  # 10
    (133.188, 4.46, 1.717),
    (-23.84, 185.7459, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4955701A/embodiment-5")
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
