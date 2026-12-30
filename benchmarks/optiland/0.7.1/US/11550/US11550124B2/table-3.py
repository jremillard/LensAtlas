"""Camera lens, 6 elements, 6.1 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ROWS = [  # radius, thickness, index
    (-16.164, 1.0, 1.52),  # 1
    (4.587, 2.0, None),
    (11.844, 1.58, 1.9),
    (-20.597, 0.1, None),
    (7.568, 2.36, 1.83),  # 5
    (7.172, 0.9, None),
    (-38.734, 0.5, 1.92),
    (5.774, 2.8, 1.6),
    (-5.519, 0.1, None),
    (7.688, 3.08, 1.83),  # 10
    (17.384, 0.7, None),
    (INF, 0.55, 1.517),
    (INF, 3.82, None),
    (INF, 0.4, 1.517),
    (INF, 0.24607, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11550124B2/table-3")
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
