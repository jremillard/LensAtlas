"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/8, magnification 1, f/8. Optiland 0.7.1.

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
DISTANCE = 177.23  # of the object

ROWS = [  # radius, thickness, index
    (57.586, 6.49, 1.834),  # 1
    (-128.009, 0.85, None),
    (-111.742, 1.32, 1.72047),
    (17.92, 0.15, None),
    (18.686, 3.25, 1.863),  # 5
    (53.84, 21.72, None),
    (-53.84, 3.25, 1.863),
    (-18.686, 0.15, None),
    (-17.92, 1.32, 1.72047),
    (111.742, 0.85, None),  # 10
    (128.009, 6.49, 1.834),
    (-57.586, 177.2301, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4955701A/embodiment-2")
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
