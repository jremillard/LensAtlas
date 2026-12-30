"""Endoscope objective, 9 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.6623, 1.883),  # 1
    (1.9404, 0.7629, None),
    (INF, 0.0497, None),
    (INF, 0.9935, 1.518),
    (INF, 0.1714, None),  # 5
    (-5.68, 0.3893, 1.883),
    (3.4284, 0.3104, None),
    (94.611, 0.7739, 1.92286),
    (-3.7903, 0.6623, None),
    (-7.1402, 0.4967, 1.883),  # 10
    (-8.2872, 1.5233, None),
    (INF, 0.0497, None),
    (-63.3015, 0.8867, 1.92286),
    (-2.8981, 0.4139, 2.0033),
    (8.3149, 0.0331, None),  # 15
    (INF, 0.0497, None),
    (INF, 0.7858, 1.48749),
    (-2.3952, 0.0828, None),
    (3.6431, 1.2605, 1.48749),
    (-1.889, 0.4967, 1.92286),  # 20
    (-2.9467, 0.7933, None),
    (INF, 0.0497, None),
    (INF, 0.0546, 1.53),
    (INF, 5.9741, 1.72916),
    (INF, 0.0166, 1.51),  # 25
    (INF, 0.8279, 1.61062),
    (INF, 0.3312, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9182585B2/lens-table-7")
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
