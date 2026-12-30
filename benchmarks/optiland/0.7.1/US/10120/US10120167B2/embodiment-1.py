"""Miniature camera lens, 5 elements, 3.868 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.67416, 0.033229, 0.011547, 0.014304, -0.046353, -0.0024386, 0.063228, -0.069968),
    2: (57.384, -0.16641, 0.2243, -0.17144, -0.050403, -0.03618, -0.011004, 0.054976),
    3: (260.3, -0.046536, 0.31377, -0.26378, 0.07935, 0.054462, -0.24104, 0.22169),
    4: (34.087, 0.060009, 0.2394, -0.23706, -0.010315, 0.22101, 0.51768, -0.75282),
    5: (2127.6, -0.24523, -0.036831, 0.15816, -0.7174, 0.28659, 1.6794, -1.7485),
    6: (-71.08, -0.19318, -0.017759, 0.027535, -0.080542, -0.042876, 0.33456, -0.19639),
    7: (2.0917, 0.001409, -0.0072538, 0.027686, -0.044953, 0.026438, -0.003209, -0.0010495),
    8: (-3.4792, -0.057393, 0.022348, 0.020871, -0.014505, 0.0023879, 0.00042488, -0.00013587),
    9: (-26.101, -0.11734, 0.048301, -0.0087387, 0.00076738, -2.7024e-06, -3.5068e-06, 3.5564e-09),
    10: (-10.221, -0.073911, 0.026388, -0.0070018, 0.00095921, -2.959e-05, -8.5802e-06, 7.9222e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.336, 0.617, 1.5441),  # 1
    (7.448, 0.043, None),
    (-18.714, 0.26, 1.651),
    (6.151, 0.314, None),
    (-38.944, 0.145, 1.689),  # 5
    (1752.384, 0.443, None),
    (-4.512, 0.737, 1.5441),
    (-1.057, 0.32, None),
    (-3.472, 0.397, 1.5352),
    (1.535, 0.346, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.595, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10120167B2/embodiment-1")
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
