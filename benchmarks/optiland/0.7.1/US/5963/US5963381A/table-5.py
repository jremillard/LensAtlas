"""Camera lens, 5 elements, 5.7 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.29  # no value depends on it

ROWS = [  # radius, thickness, index
    (-15.056, 0.7, 1.62287),  # 1
    (3.729, 0.77, None),
    (-44.757, 2.11, 1.82017),
    (-5.116, 4.26, None),
    (27.018, 2.32, 1.71615),  # 5
    (-6.792, 0.3, None),
    (31.625, 0.74, 1.85503),
    (5.096, 0.36, None),
    (10.644, 2.58, 1.71615),
    (-9.956, 3.61, None),  # 10
    (INF, 4.15, 1.51872),
    (INF, 0.001953, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5963381A/table-5")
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
