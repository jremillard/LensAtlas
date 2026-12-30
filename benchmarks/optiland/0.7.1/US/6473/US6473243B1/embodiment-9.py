"""Lithography lens with mirrors, 157 nm, NA 0.75, table 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 75.8647  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 1.3991e-07, 4.0015e-12, 3.5814e-16, 2.6293e-20, -7.5676e-24, 3.1558e-28),
    6: (0.0, 5.1509e-08, -5.6993e-12, 7.4009e-17, -1.0761e-20, 1.2317e-24, -3.9961e-29),
    8: (0.0, -1.1026e-07, 1.461e-12, 2.9376e-16, -9.3449e-21, -1.8853e-25, 1.7087e-30),
    9: (0.0, -1.574e-07, -2.586e-11, -1.4744e-15, -2.5569e-19, 3.1809e-24, -6.7776e-27),
    11: (0.0, 2.154e-08, 5.9335e-11, 1.1166e-16, -4.9143e-19, 4.7574e-23, 7.5819e-28),
    14: (0.0, -6.8114e-09, -4.9305e-11, 8.9448e-16, -5.2007e-20, -6.902e-23, 3.8255e-27),
    16: (0.0, -5.7478e-08, -8.1295e-12, -3.5513e-15, -6.3355e-19, 7.6282e-23, -3.709e-26),
    18: (0.0, -6.5369e-08, 9.5726e-12, 5.8529e-15, 5.9762e-20, 6.1398e-24, -9.6136e-27),
    20: (0.0, -1.6135e-08, 1.2448e-11, -2.7569e-15, 2.181e-19, 1.2477e-24, -4.7232e-27),
    23: (0.0, 7.8083e-09, 1.2104e-11, 2.9461e-15, -2.1647e-20, 3.1859e-23, 3.7037e-27),
    24: (0.0, -6.1057e-08, -1.3001e-11, 1.7148e-15, -1.9337e-19, 1.514e-23, 7.5042e-28),
    28: (0.0, -7.1641e-08, 9.5614e-12, 7.2067e-16, 3.0907e-20, -7.4253e-24, 1.4707e-28),
    31: (0.0, 3.0509e-08, 8.0986e-12, 4.952e-16, 9.3365e-20, -1.6508e-23, 2.8405e-27),
    37: (0.0, 1.2052e-09, -3.9716e-16, -7.0721e-20, 6.5028e-25, -2.3785e-30, 1.6673e-35),
    39: (0.0, 1.2052e-09, -3.9716e-16, -7.0721e-20, 6.5028e-25, -2.3785e-30, 1.6673e-35),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-138.865, 40.0, 1.559238),  # 1
    (-178.8588, 12.1586, None),
    (-391.5927, 40.0, 1.559238),
    (-130.5445, 12.6974, None),
    (-1084.4149, 40.0, 1.559238),  # 5
    (-200.0, 1.0, None),
    (17587.7644, 20.5646, 1.559238),
    (288.1756, 170.5608, None),
    (-1672.995, 40.0, 1.559238),
    (-281.6585, 53.0696, None),  # 10
    (2601.8744, 20.0, 1.559238),
    (-882.4457, 6.8108, None),
    (INF, 8.2949, None),
    (862.41, 40.0, 1.559238),
    (279.704, 1.0, None),  # 15
    (200.9038, 37.7536, 1.559238),
    (-24029.7696, 33.4585, None),
    (1180.0586, 40.0, 1.559238),
    (182.3363, 1.0, None),
    (147.6961, 39.7606, 1.559238),  # 20
    (-23525.3704, 16.84, None),
    (1074.5932, 39.609, 1.559238),
    (3065.3181, 3.6505, None),
    (1780.4798, 20.0, 1.559238),
    (867.2991, 43.176, None),  # 25
    (488.6712, 29.7592, 1.559238),
    (-250.0, 1.0, None),
    (652.1667, 24.0002, 1.559238),
    (-250.0, 1.0, None),
    (-508.1135, 40.0, 1.559238),  # 30
    (-195.7954, 1.0, None),
    (-662.4741, 20.0, 1.559238),
    (-258.5729, 72.4163, None),
    (-143.5452, 20.0, 1.559238),
    (114.3829, 15.0, None),  # 35
    (436.0719, 290.6011, None),
    (-2770.8948, -290.6011, "mirror"),
    (436.0719, 290.6011, "mirror"),
    (-2770.8948, 13.0, None),  # 39
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473243B1/embodiment-9")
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
