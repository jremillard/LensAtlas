"""Lithography lens with mirrors, 157 nm, NA 0.75, table 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1571  # um
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 34.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -1.24195e-08, -2.0105e-13, 1.36116e-18, -3.69989e-22, 5.71614e-26, -3.00137e-30),
    10: (0.0, -4.39665e-09, 4.42003e-14, 1.81557e-18, -1.48322e-22, 0.0, 0.0),
    12: (0.0, -2.14071e-09, 1.47481e-14, 1.28674e-18, -8.43005e-23, 0.0, 0.0),
    13: (0.0, 4.39665e-09, -4.42003e-14, -1.81557e-18, 1.48322e-22, 0.0, 0.0),
    33: (0.0, 2.90547e-08, -1.69007e-13, -3.34287e-18, 4.20422e-22, 0.0, 0.0),
    43: (0.0, -8.316e-08, 1.76877e-13, 8.02277e-17, -1.76968e-21, 0.0, 0.0),
    48: (0.0, 1.17497e-07, -2.25496e-11, 1.1164e-14, -2.86686e-18, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (251.3873, 38.497396, 1.55971),  # 1
    (603.00415, 90.0, None),
    (INF, 460.459734, None),
    (INF, 0.0, None),
    (-258.5964, 22.0, 1.55971),  # 5
    (-515.99269, 26.483445, None),
    (-403.6314, 13.0, 1.55971),
    (-928.08447, 37.9519, None),
    (-173.01949, 14.0, 1.55971),
    (-289.04453, 3.607524, None),  # 10
    (INF, 1e-05, "mirror"),
    (267.3015, 3.607524, "mirror"),
    (289.04453, 14.0, 1.55971),
    (173.01949, 37.9519, None),
    (928.08447, 13.0, 1.55971),  # 15
    (403.6314, 26.483445, None),
    (515.99269, 22.0, 1.55971),
    (258.5964, 0.0, None),
    (INF, 447.459734, None),
    (INF, 60.0, None),  # 20
    (INF, 15.356414, None),
    (INF, 40.0, None),
    (INF, 0.0, None),
    (633.39437, 35.0, 1.55971),
    (-347.37162, 119.686124, None),  # 25
    (-211.26446, 20.0, 1.55971),
    (-237.58727, 1.055156, None),
    (550.08434, 40.0, 1.55971),
    (-612.80061, 40.249917, None),
    (-201.71052, 35.0, 1.55971),  # 30
    (-322.7056, 321.354243, None),
    (-585.62058, 9.084229, 1.55971),
    (367.5956, 18.890606, None),
    (1167.4484, 32.0, 1.55971),
    (-274.28444, 43.654547, None),  # 35
    (189.47888, 45.0, 1.55971),
    (724.11587, 12.838681, None),
    (INF, 29.998948, None),
    (299.02718, 33.232875, 1.55971),
    (1469.50622, 12.57483, None),  # 40
    (161.1086, 31.660134, 1.55971),
    (1679.93121, 12.291388, None),
    (-1595.69234, 44.999319, 1.55971),
    (-574.39812, 1.0, None),
    (105.01287, 35.374148, 1.55971),  # 45
    (447.38323, 1.0, None),
    (518.28016, 36.324916, 1.55971),
    (-590.37066, 12.07007, None),  # 48
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665126B2/embodiment-9")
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
