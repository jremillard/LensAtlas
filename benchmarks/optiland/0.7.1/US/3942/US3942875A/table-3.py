"""Camera lens, 8 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (59.584, 13.12, 1.713),  # 1
    (606.1, 0.1, None),
    (44.062, 5.901, 1.805),
    (29.686, 12.165, 1.743),
    (50.109, 3.8, None),  # 5
    (-384.628, 2.478, 1.72),
    (27.19, 15.955, None),
    (79.129, 10.759, 1.743),
    (-25.062, 3.5, 1.64),
    (-209.527, 0.144, None),  # 10
    (156.254, 3.57, 1.65),
    (34.143, 7.989, 1.532),
    (-718.936, 41.53694, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3942875A/table-3")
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
