"""Camera lens, 12 elements, 236 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (118.597, 12.8, 1.4952),  # 1
    (-317.987, 0.336, None),
    (91.844, 11.6, 1.4952),
    (-637.093, 2.016, None),
    (-391.734, 2.96, 1.6815),  # 5
    (132.684, 62.4, None),
    (-104.212, 2.0, 1.65446),
    (-163.145, 1.08, None),
    (85.118, 3.2, 1.60311),
    (474.044, 2.4, None),  # 10
    (-1363.419, 5.2, 1.71736),
    (-53.358, 1.48, 1.60311),
    (338.866, 2.52, None),
    (-173.4, 1.36, 1.67),
    (52.435, 2.0, None),  # 15
    (40.163, 1.5, 1.5834),
    (50.774, 2.0, None),
    (70.431, 2.0, 1.5834),
    (47.223, 9.0, None),
    (INF, 1.2, None),  # 20
    (521.11, 5.6, 1.60311),
    (-33.634, 1.28, 1.65446),
    (-63.807, 24.64, None),
    (INF, 1.44, 1.5168),
    (INF, 57.378136, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6046852A/embodiment-3")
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
