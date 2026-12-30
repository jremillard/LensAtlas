"""Camera lens, 6 elements, 7.77 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.39  # no value depends on it

ROWS = [  # radius, thickness, index
    (15.566, 4.76, 1.8),  # 1
    (70.744, 0.5, None),
    (42.143, 2.0, 1.8),
    (4.724, 8.22, None),
    (-33.15, 3.84, 1.77557),  # 5
    (-10.018, 7.69, None),
    (-132.31, 0.8, 1.84666),
    (8.996, 4.37, 1.79992),
    (-19.934, 0.15, None),
    (12.98, 3.12, 1.8),  # 10
    (43.657, 1.0, None),
    (INF, 4.0, 1.5168),
    (INF, 5.694182, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513046A/embodiment-2")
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
