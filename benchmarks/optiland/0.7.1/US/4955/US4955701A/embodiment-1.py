"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/12.3, magnification 1, f/12.3. Optiland 0.7.1.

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
DISTANCE = 191.955  # of the object

ROWS = [  # radius, thickness, index
    (14.486, 1.97, 1.63854),  # 1
    (45.761, 0.0, None),
    (45.761, 1.09, 1.6134),
    (12.427, 1.87, None),
    (20.701, 1.17, 1.717),  # 5
    (26.321, 4.72, None),
    (-26.321, 1.17, 1.717),
    (-20.701, 1.87, None),
    (-12.427, 1.09, 1.6134),
    (-45.761, 0.0, None),  # 10
    (-45.761, 1.97, 1.63854),
    (-14.486, 191.9548, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4955701A/embodiment-1")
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
