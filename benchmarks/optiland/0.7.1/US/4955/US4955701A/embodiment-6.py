"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/9, magnification 0.5, f/9. Optiland 0.7.1.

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
DISTANCE = 285.854  # of the object

ROWS = [  # radius, thickness, index
    (24.131, 4.03, 1.717),  # 1
    (-104.546, 0.41, None),
    (-87.226, 1.3, 1.65412),
    (20.525, 0.39, None),
    (34.292, 1.56, 1.744),  # 5
    (45.442, 11.11, None),
    (-32.727, 2.0, 1.744),
    (-21.386, 0.42, None),
    (-17.515, 1.58, 1.65412),
    (125.633, 0.3, None),  # 10
    (137.438, 4.23, 1.717),
    (-25.635, 137.2052, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4955701A/embodiment-6")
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
