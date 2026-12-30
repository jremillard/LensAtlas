"""Endoscope objective, 5 elements, 1 mm, f/4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3765, 1.88815),  # 1
    (1.1332, 0.8964, None),
    (INF, 1.2549, 1.523),
    (INF, 0.3137, None),
    (INF, 1.5686, 1.88815),  # 5
    (-2.3611, 0.0471, None),
    (INF, 0.0471, None),
    (INF, 1.2489, None),
    (5.8209, 1.4588, 1.88815),
    (-1.9255, 0.549, 1.97189),  # 10
    (INF, 0.7792, None),
    (2.5596, 1.1765, 1.51825),
    (INF, 0.0157, 1.515),
    (INF, 0.7843, 1.6135),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12032153B2/example-3")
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
