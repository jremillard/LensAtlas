"""Copying lens, 8 elements, 1 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.17723, 0.03477, 1.63854),  # 1
    (0.26685, 0.00436, None),
    (0.16002, 0.02045, 1.68893),
    (0.12269, 0.04681, None),
    (1.15057, 0.01477, 1.51633),  # 5
    (22.72233, 0.01136, None),
    (INF, 0.01102, 1.71736),
    (2.13903, 0.02806, None),
    (INF, 0.02806, None),
    (-2.13903, 0.01102, 1.71736),  # 10
    (INF, 0.01136, None),
    (-22.72233, 0.01477, 1.51633),
    (-1.15057, 0.04681, None),
    (-0.12269, 0.02045, 1.68893),
    (-0.16002, 0.00436, None),  # 15
    (-0.26685, 0.03477, 1.63854),
    (-0.17723, 0.8037313, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4953958A/embodiment-1")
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
