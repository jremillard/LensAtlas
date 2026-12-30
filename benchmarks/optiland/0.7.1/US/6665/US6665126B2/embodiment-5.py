"""Lithography lens with mirrors, 157 nm, NA 0.75, table 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1571  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 34.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    23: (0.0, -9.83943e-09, 1.97982e-14, 3.31141e-18, -5.46921e-22, 4.76298e-26, -1.65982e-30),
    30: (0.0, 1.02239e-08, 3.75361e-13, 2.02452e-17, -1.58059e-23, 1.05932e-25, -7.46588e-31),
    36: (0.0, 1.32547e-08, 1.96227e-13, 4.95156e-18, 1.79425e-22, 6.81679e-26, 4.39118e-30),
    47: (0.0, 1.79402e-07, -3.98734e-11, -2.17607e-14, 6.8463e-17, -7.03555e-20, 2.662e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (326.89134, 18.0, 1.55971),  # 1
    (7134.752, 91.0, None),
    (INF, 438.917225, None),
    (INF, 0.0, None),
    (386.39605, 22.0, 1.55971),  # 5
    (3173.108, 23.0, None),
    (-263.73446, 13.0, 1.55971),
    (1274.997, 36.757293, None),
    (-173.05552, 14.0, 1.55971),
    (-398.57456, 12.32563, None),  # 10
    (INF, 1e-05, "mirror"),
    (246.26462, 12.32563, "mirror"),
    (398.57456, 14.0, 1.55971),
    (173.05552, 36.757293, None),
    (-1274.997, 13.0, 1.55971),  # 15
    (263.73446, 23.0, None),
    (-3173.108, 22.0, 1.55971),
    (-386.39605, 0.0, None),
    (INF, 435.917225, None),
    (INF, 78.197752, None),  # 20
    (INF, 60.0, None),
    (INF, -0.037541, None),
    (305.29233, 35.0, 1.55971),
    (-609.90977, 175.0, None),
    (-211.27437, 20.0, 1.55971),  # 25
    (-296.9343, 1.0, None),
    (918.04784, 32.0, 1.55971),
    (-450.01625, 10.220682, None),
    (211.00994, 35.000041, 1.55971),
    (147.86638, 291.880529, None),  # 30
    (302.52916, 14.999813, 1.55971),
    (182.15262, 32.488787, None),
    (325.54311, 32.0, 1.55971),
    (-472.69366, 3.402424, None),
    (132.72874, 19.621815, 1.55971),  # 35
    (197.27963, 19.825, None),
    (INF, 30.9762, None),
    (1247.889, 21.0, 1.55971),
    (-441.06952, 1.0, None),
    (106.43847, 30.279452, 1.55971),  # 40
    (390.31325, 17.37673, None),
    (-262.38753, 10.0, 1.55971),
    (8245.04, 1.0, None),
    (105.22412, 35.374148, 1.55971),
    (380.8693, 1.0, None),  # 45
    (131.60165, 36.324916, 1.55971),
    (-9747.897, 12.069889, None),  # 47
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665126B2/embodiment-5")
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
