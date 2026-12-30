"""Cinema projection lens, 60 mm, F/1.9, seven single lenses, for a curved film. Optiland 0.7.1.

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
    (60.583, 6.215, 1.68893),  # 1
    (-75.475, 0.8, None),
    (-55.307, 2.765, 1.71736),
    (-656.958, 0.2, None),
    (28.998, 6.912, 1.64),  # 5
    (-120.159, 0.2, None),
    (-608.478, 6.617, 1.6727),
    (19.868, 12.062, None),
    (-17.785, 2.556, 1.71736),
    (149.747, 1.0, None),  # 10
    (-184.302, 6.195, 1.7),
    (-25.205, 0.1, None),
    (64.146, 9.399, 1.7),
    (-47.864, 35.569, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6795255B2/table-2")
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
