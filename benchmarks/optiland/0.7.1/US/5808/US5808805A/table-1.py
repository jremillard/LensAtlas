"""Lithography lens with a concave mirror, 193 nm, NA 0.4, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 30
EPD = 1.0  # no value depends on it
DISTANCE = 2.2  # of the object

ROWS = [  # radius, thickness, index
    (45.87, 15.0, 1.561),  # 1
    (321.75, 7.5, None),
    (4161.48, 6.0, 1.561),
    (56.56, 11.7, None),
    (243.98, 10.0, 1.561),  # 5
    (-89.98, 7.3, None),
    (-50.58, 6.0, 1.561),
    (46.8, 5.0, None),
    (INF, 30.0, 1.561),
    (INF, 52.6, None),  # 10
    (INF, 27.0, None),
    (-76.04, 6.9, 1.561),
    (-140.44, 4.1, None),
    (-89.27, -4.1, "mirror"),
    (-140.44, -6.9, 1.561),  # 15
    (-76.04, -79.6, None),
    (INF, -30.0, 1.561),
    (INF, -5.0, None),
    (41.51, -6.0, 1.561),
    (39.05, -1.0, None),  # 20
    (-244.39, -10.0, 1.561),
    (64.38, -1.0, None),
    (140.6, -6.0, 1.561),
    (82.2, -1.0, None),
    (-146.49, -9.4, 1.561),  # 25
    (114.12, -32.9, None),
    (-84.53, -6.0, 1.561),
    (182.36, -1.0, None),
    (-48.17, -6.0, 1.561),
    (-194.47, -4.0, None),  # 30
    (48.51, -5.6, 1.561),
    (-58.04, -4.3, None),
    (-207.4, -8.2, 1.561),
    (118.99, -0.3, None),
    (-103.13, -8.2, 1.561),  # 35
    (61.92, -3.7, None),
    (38.44, -6.7, 1.561),
    (42.44, -1.0, None),
    (-308.23, -8.0, 1.561),
    (71.28, -1.0, None),  # 40
    (-19.58, -5.7, 1.561),
    (-16.97, -2.5, None),
    (-19.43, -8.0, 1.561),
    (-51.61, -0.5, None),
    (-108.17, -3.7, 1.561),  # 45
    (-39.1, -7.200953, None),  # 46
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808805A/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
