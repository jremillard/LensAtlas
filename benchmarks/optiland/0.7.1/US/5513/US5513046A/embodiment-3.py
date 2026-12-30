"""Camera lens, 6 elements, 8.23 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

ROWS = [  # radius, thickness, index
    (7.799, 5.17, 1.52),  # 1
    (40.172, 0.5, None),
    (15.059, 0.8, 1.63251),
    (3.496, 4.46, None),
    (-3.175, 1.39, 1.52),  # 5
    (-3.76, 4.61, None),
    (26.869, 2.5, 1.84666),
    (7.869, 4.67, 1.6871),
    (-11.422, 0.15, None),
    (11.139, 1.84, 1.68869),  # 10
    (73.74, 1.0, None),
    (INF, 4.0, 1.5168),
    (INF, 5.719742, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513046A/embodiment-3")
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
