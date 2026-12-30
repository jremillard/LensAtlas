"""Micro film lens for 365 nm, 1/10, NA 0.30, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (-1.7856, 0.2148, 1.64089),  # 1
    (1.2886, 0.3436, 1.64083),
    (-38.9024, 1.3916, None),
    (41.5498, 0.2792, 1.64083),
    (-3.4487, 0.0086, None),  # 5
    (2.515, 0.3651, 1.64083),
    (-11.3553, 0.0041, None),
    (1.4984, 0.2645, 1.64083),
    (2.745, 0.0041, None),
    (1.0711, 0.235, 1.64083),  # 10
    (1.3387, 0.0041, None),
    (0.8123, 0.3942, 1.58016),
    (-3.4653, 0.0828, 1.67357),
    (0.3485, 0.2898, None),
    (-1.1694, 0.1469, 1.67357),  # 15
    (-2.0685, 0.0335, None),
    (-1.9939, 0.0726, 1.5493),
    (0.456, 0.1597, 1.66596),
    (-0.8228, 0.0282, None),
    (0.4608, 0.2804, 1.50405),  # 20
    (0.6119, 0.01768292, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4201440A/embodiment-2")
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
