"""Endoscope objective, 8 elements, 1 mm, f/5.088. Optiland 0.7.1.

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
    (INF, 0.2376, 1.883),  # 1
    (0.5877, 0.6713, None),
    (2.1437, 0.4852, 1.64769),
    (-1.1471, 0.1114, None),
    (INF, 0.0223, None),  # 5
    (INF, 0.297, 1.52287),
    (INF, 0.0223, None),
    (INF, 1.1136, 1.52),
    (INF, 0.0742, None),
    (2.7122, 0.8166, 1.51633),  # 10
    (-0.8444, 0.224, 1.84666),
    (-2.1696, 0.5197, None),
    (2.8953, 0.5197, 1.7725),
    (INF, 1.2177, 1.52287),
    (INF, 0.02966226, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5444574A/embodiment-4")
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
