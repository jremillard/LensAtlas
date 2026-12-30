"""Camera lens, 6 elements, 10 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.5  # no value depends on it

ROWS = [  # radius, thickness, index
    (9.294, 1.09, 1.757),  # 1
    (59.204, 0.042, None),
    (4.443, 1.433, 1.717),
    (INF, 0.723, 1.673),
    (2.853, 0.372, None),  # 5
    (INF, 0.438, None),
    (-5.057, 0.698, 1.673),
    (7.457, 1.204, 1.717),
    (-7.457, 0.126, None),
    (16.987, 2.271, 1.773),  # 10
    (-16.987, 5.255114, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7054076B2/table-7")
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
