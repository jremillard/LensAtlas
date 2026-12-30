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
    (10.109, 1.178, 1.744),  # 1
    (INF, 0.024, None),
    (4.593, 1.272, 1.744),
    (INF, 0.718, 1.75),
    (3.109, 0.369, None),  # 5
    (INF, 0.435, None),
    (-4.404, 0.695, 1.717),
    (5.733, 1.673, 1.744),
    (-5.733, 0.126, None),
    (19.846, 1.178, 1.744),  # 10
    (-19.846, 6.392354, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7054076B2/table-8")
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
