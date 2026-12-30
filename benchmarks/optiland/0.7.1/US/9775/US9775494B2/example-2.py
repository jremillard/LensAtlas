"""Endoscope objective, 4 elements, 1 mm, f/5.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5849, 1.883),  # 1
    (1.3488, 0.9358, None),
    (INF, 0.5849, 1.51633),
    (INF, 0.0585, None),
    (INF, 3.3878, 1.883),  # 5
    (INF, 0.0, None),
    (INF, 0.1901, None),
    (4.7265, 1.1067, 1.72916),
    (-3.3389, 0.0731, None),
    (INF, 0.8773, 1.521),  # 10
    (INF, 0.1024, None),
    (2.5638, 1.9281, 1.58913),
    (-1.6295, 0.4533, 1.92286),
    (-17.7766, 0.5258, None),
    (INF, 0.4825, 1.51633),  # 15
    (INF, 0.0146, 1.513),
    (INF, 0.5849, 1.61062),
    (INF, -0.039703, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9775494B2/example-2")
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
