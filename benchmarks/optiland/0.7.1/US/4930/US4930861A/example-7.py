"""Camera lens, 4 elements, 1 mm, f/4.818. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.0114, None),  # 1
    (INF, 0.0381, 1.51633),
    (INF, 0.6928, None),
    (1.1878, 0.1424, 1.717),
    (-0.6226, 0.0754, None),  # 5
    (-0.3529, 0.0628, 1.6727),
    (0.6151, 0.0911, None),
    (1.0467, 0.1142, 1.51633),
    (0.5224, 0.1142, 1.6968),
    (-0.6285, 0.1904, None),  # 10
    (INF, 0.0609, 1.51633),
    (INF, 0.733085, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4930861A/example-7")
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
