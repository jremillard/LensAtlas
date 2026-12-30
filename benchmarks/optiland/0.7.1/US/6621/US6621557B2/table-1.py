"""Lithography lens with two mirrors, 157 nm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 90.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 8.50114e-09, 9.40854e-14, 3.85092e-18, -5.46679e-22, 0.0, 0.0),
    3: (0.0, -1.42904e-10, 6.60616e-14, 3.65786e-18, -1.09842e-22, 4.97484e-27, 0.0),
    5: (0.0, 5.80903e-09, 1.21604e-13, 1.20391e-17, 1.4544e-22, 6.87071e-27, 0.0),
    7: (0.0, -6.83384e-09, 5.93636e-13, 6.46685e-18, 5.93586e-22, 9.08641e-26, 0.0),
    10: (0.0, -1.19158e-08, 5.20234e-12, 1.6841e-16, 6.16591e-21, -3.28458e-25, 0.0),
    12: (0.0, 3.04547e-08, -2.21766e-12, 1.10527e-16, -3.25713e-21, 1.29445e-25, 0.0),
    14: (0.0, -3.768e-08, 1.05958e-13, -2.08225e-17, 1.53887e-21, -1.62147e-25, 0.0),
    17: (0.0, 1.0716e-08, -1.20868e-13, -2.81385e-18, 2.81683e-21, 0.0, 0.0),
    18: (91.723346, 5.77862e-10, -2.56941e-14, 1.81191e-18, -4.17947e-23, 1.10317e-27, -1.11337e-32),
    20: (91.723346, 5.77862e-10, -2.56941e-14, 1.81191e-18, -4.17947e-23, 1.10317e-27, -1.11337e-32),
    22: (91.723346, 5.77862e-10, -2.56941e-14, 1.81191e-18, -4.17947e-23, 1.10317e-27, -1.11337e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1040.1889, 16.8787, 1.56),  # 1
    (-284.5252, 441.086, None),
    (248.9993, 31.6042, 1.56),
    (1868.1161, 86.0264, None),
    (-256.4757, 15.0, 1.56),  # 5
    (-1079.5886, 1.0001, None),
    (160.4237, 39.0505, 1.56),
    (1268.4783, 3.7, None),
    (INF, 70.0471, None),
    (-129.2757, 15.0, 1.56),  # 10
    (-277.5549, 78.6066, None),
    (-1494.7189, 45.0, 1.56),
    (-238.2212, 91.8347, None),
    (365.9254, 18.9298, 1.56),
    (-701.6534, 129.1513, None),  # 15
    (4243.7172, 16.9695, 1.56),
    (-216.4772, 290.1728, None),
    (-2125.3388, 59.9425, 1.56),
    (5996.9618, -59.9425, "mirror"),
    (-2125.3388, -230.3293, None),  # 20
    (350.1412, 230.3293, "mirror"),
    (-2125.3388, 59.9425, 1.56),
    (5996.9618, 10.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621557B2/table-1")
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
