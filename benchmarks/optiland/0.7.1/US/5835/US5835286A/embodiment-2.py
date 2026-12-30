"""Camera lens, 9 elements, 55 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (47.529, 5.5642, 1.804),  # 1
    (166.0697, 0.1, None),
    (29.1493, 5.5747, 1.7865),
    (54.6427, 1.2922, None),
    (100.0344, 1.9, 1.68893),  # 5
    (19.905, 1.9, 1.7859),
    (19.7377, 7.4732, None),
    (INF, 4.2625, None),
    (-38.0892, 6.1567, 1.70154),
    (-17.2836, 1.9, 1.7495),  # 10
    (-51.9093, 0.1, None),
    (36.0019, 7.6754, 1.497),
    (-60.5726, 7.3838, None),
    (159.3934, 9.1431, 1.7725),
    (-168.6921, 11.6742, None),  # 15
    (-22.1595, 1.9, 1.51602),
    (-86.6002, 7.029619, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-2")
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
