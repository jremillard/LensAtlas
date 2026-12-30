"""Lithography lens, two times smaller, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (43.41538, 6.480122, 1.6935),  # 1
    (308.90689, 0.1, None),
    (34.60635, 5.714502, 1.7003),
    (72.67101, 3.685353, None),
    (143.71997, 2.194718, 1.68893),  # 5
    (23.23475, 7.610805, None),
    (INF, 3.489249, 1.69895),
    (142.20425, 2.326166, 1.713),
    (INF, 15.867274, None),
    (-21.81461, 3.333307, 1.6935),  # 10
    (-20.62952, 2.099601, None),
    (-21.07478, 6.774572, 1.68893),
    (-31.14837, 0.183597, None),
    (1984.65, 4.725967, 1.61272),
    (-58.36856, 99.867, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5103342A/embodiment-1")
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
