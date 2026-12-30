"""Miniature camera lens, 6 elements, 4.81 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.95, 0.0321183, 0.00314673, 0.0101081, -0.00949564, 0.00360053, 0.0),
    2: (0.0, -0.0497186, 0.0368929, -0.0260349, 0.0129673, -0.00156224, 0.0),
    3: (-2.18, -0.0173013, 0.0167916, 0.012231, -0.00635664, 0.00407778, 0.0),
    4: (1.74, 0.000434455, 0.00178154, 0.0822195, -0.0988721, 0.0661199, 0.0),
    5: (0.0, -0.0718691, 0.0270321, -0.0257057, 0.0154301, -0.00132877, 0.0),
    6: (0.0, -0.0944274, 0.0105783, -0.0161976, 0.0158215, -0.00292432, 0.0),
    7: (-54.58, -0.0137922, -0.0208053, -0.013767, 0.00894326, -0.00143645, 0.0),
    8: (-3.74, -0.0224748, -0.0137069, 0.00868116, -0.00202814, 0.000155381, 0.0),
    9: (-19.84, -0.0428128, -0.114183, 0.0866318, -0.026339, 0.00377907, -0.000210977),
    10: (-47.82, -0.0525457, -0.0367961, 0.0213394, -0.0042358, 0.000378772, -1.27844e-05),
    11: (-78.71, -0.156116, 0.0478496, -0.00653124, 0.000439418, -1.21226e-05, 1.84368e-08),
    12: (-10.98, -0.0631606, 0.0165466, -0.00247654, 0.000161447, -1.46987e-06, -1.78947e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.554, 0.71, 1.4971),  # 1
    (4.842, 0.11, None),
    (3.004, 0.25, 2.00178),
    (2.463, 0.71, None),
    (-39.275, 0.37, 1.54358),  # 5
    (-148.87, 0.31, None),
    (9.155, 0.39, 1.54358),
    (-93.0, 0.35, None),
    (16.313, 0.48, 1.63548),
    (32.0, 0.11, None),  # 10
    (2.426, 0.38, 1.53484),
    (1.27, 0.48, None),
    (INF, 0.21, 1.5168),
    (INF, 0.39, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9664881B2/embodiment-1")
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
