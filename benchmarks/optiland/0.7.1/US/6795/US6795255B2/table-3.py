"""Cinema projection lens, 60 mm, F/1.9, seven single lenses, for a flat film. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (58.672, 6.436, 1.68893),  # 1
    (-69.023, 0.8, None),
    (-52.519, 2.892, 1.71736),
    (-2339.829, 0.2, None),
    (25.774, 7.955, 1.64),  # 5
    (-140.168, 0.2, None),
    (738.395, 4.0, 1.6727),
    (18.251, 12.868, None),
    (-16.267, 3.0, 1.71736),
    (112.132, 1.3, None),  # 10
    (-188.336, 5.849, 1.7),
    (-24.858, 0.1, None),
    (70.379, 8.858, 1.7),
    (-40.309, 36.617, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6795255B2/table-3")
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
