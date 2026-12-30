"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/7.5, magnification 1, f/7.5. Optiland 0.7.1.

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
DISTANCE = 186.612  # of the object

ROWS = [  # radius, thickness, index
    (23.998, 4.45, 1.7),  # 1
    (-124.758, 0.27, None),
    (-116.169, 1.6, 1.65412),
    (18.67, 0.77, None),
    (26.639, 2.74, 1.72),  # 5
    (38.117, 8.4, None),
    (-38.117, 2.74, 1.72),
    (-26.639, 0.77, None),
    (-18.67, 1.6, 1.65412),
    (116.169, 0.27, None),  # 10
    (124.758, 4.45, 1.7),
    (-23.998, 186.613, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4955701A/embodiment-4")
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
