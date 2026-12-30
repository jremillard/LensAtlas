"""Lithography lens with mirrors, 157 nm, NA 0.75, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 242.1618  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.99908e-09, -2.61608e-14, 1.74287e-18, -8.6706e-23, 0.0, 0.0),
    3: (0.0, -1.46594e-07, -3.72404e-12, 7.48186e-17, 7.76854e-21, -9.84338e-26, 0.0),
    6: (0.0, -1.31223e-07, 4.10629e-12, 1.24814e-15, -6.18827e-20, -2.87148e-24, 0.0),
    8: (0.0, -9.95674e-08, -1.74464e-12, 4.69373e-16, -1.31864e-20, -5.68871e-24, 0.0),
    10: (0.0, 1.43307e-08, -1.22504e-13, -4.09091e-16, -1.157e-20, 0.0, 0.0),
    13: (0.0, 1.8842e-07, -6.07613e-12, 2.32619e-15, -2.0969e-19, 2.06538e-23, 0.0),
    15: (0.0, -1.45913e-07, 2.29629e-11, -4.70746e-15, 3.43229e-19, 0.0, 0.0),
    16: (18.25626, 7.1092e-09, -2.92379e-14, -4.67533e-19, 4.87403e-23, -1.11194e-27, 1.25627e-32),
    18: (18.25626, 7.1092e-09, -2.92379e-14, -4.67533e-19, 4.87403e-23, -1.11194e-27, 1.25627e-32),
    20: (18.25626, 7.1092e-09, -2.92379e-14, -4.67533e-19, 4.87403e-23, -1.11194e-27, 1.25627e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (348.3645, 20.352, 1.56),  # 1
    (-3554.8348, 467.3225, None),
    (239.8908, 34.8496, 1.56),
    (1352.4428, 15.8591, None),
    (102.0339, 25.6961, 1.56),  # 5
    (135.8731, 15.0, None),
    (INF, 33.001, None),
    (-1646.0094, 15.0, 1.56),
    (162.8326, 12.659, None),
    (3782.8629, 28.4575, 1.56),  # 10
    (-167.47, 138.8995, None),
    (-667.4486, 23.132, 1.56),
    (-98.3804, 12.2947, None),
    (238.6417, 40.0, 1.56),
    (450.8009, 367.0741, None),  # 15
    (-1060.8317, 35.7201, 1.56),
    (-12438.4006, -35.7201, "mirror"),
    (-1060.8317, -225.9787, None),
    (345.5693, 225.9787, "mirror"),
    (-1060.8317, 35.7201, 1.56),  # 20
    (-12438.4006, 10.3738, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473243B1/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
