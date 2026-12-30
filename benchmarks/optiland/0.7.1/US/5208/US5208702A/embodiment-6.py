"""Endoscope objective, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.2843, 1.883),  # 1
    (0.6347, 0.7392, None),
    (7.1449, 0.7168, 1.883),
    (-1.3822, 0.0758, None),
    (INF, 0.4972, None),  # 5
    (INF, 0.9476, 1.52),
    (INF, 0.1315, None),
    (7.014, 0.8552, 1.60729),
    (-0.9595, 0.2211, 1.84666),
    (-2.2867, 0.7169, None),  # 10
    (3.2304, 0.5054, 1.72916),
    (INF, 0.9476, 1.54814),
    (INF, 0.2527, 1.52287),
    (INF, -0.080901, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5208702A/embodiment-6")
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
