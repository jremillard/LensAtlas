"""Lithography lens with a concave mirror, 193 nm, NA 0.5, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 29  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2.2  # of the object

ROWS = [  # radius, thickness, index
    (45.63, 10.0, 1.561),  # 1
    (-183.72, 12.0, None),
    (-91.37, 6.0, 1.561),
    (47.38, 11.7, None),
    (-221.1, 10.0, 1.561),  # 5
    (-98.95, 7.3, None),
    (-110.83, 6.0, 1.561),
    (66.11, 3.0, None),
    (INF, 40.0, 1.561),
    (INF, 77.7, None),  # 10
    (-78.96, 7.2, 1.561),
    (-145.84, 4.3, None),
    (-92.7, -4.3, "mirror"),
    (-145.84, -7.2, 1.561),
    (-78.96, -77.7, None),  # 15
    (INF, -40.0, 1.561),
    (INF, -4.0, None),
    (40.58, -6.0, 1.561),
    (36.69, -1.0, None),
    (-212.61, -10.0, 1.561),  # 20
    (65.47, -1.0, None),
    (134.41, -6.0, 1.561),
    (75.11, -1.0, None),
    (-319.62, -9.4, 1.561),
    (119.09, -32.9, None),  # 25
    (-56.25, -6.0, 1.561),
    (120.67, -1.0, None),
    (-49.04, -6.0, 1.561),
    (-99.71, -4.0, None),
    (48.5, -5.6, 1.561),  # 30
    (-54.15, -4.3, None),
    (361.48, -8.2, 1.561),
    (76.92, -0.3, None),
    (-145.52, -8.2, 1.561),
    (71.54, -3.7, None),  # 35
    (37.19, -6.7, 1.561),
    (41.33, -1.0, None),
    (-194.05, -8.0, 1.561),
    (62.51, -1.0, None),
    (-17.77, -5.7, 1.561),  # 40
    (-13.88, -2.5, None),
    (-17.52, -8.0, 1.561),
    (-93.95, -0.5, None),
    (-98.19, -3.7, 1.561),
    (-31.3, -7.139444, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808805A/table-2")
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
