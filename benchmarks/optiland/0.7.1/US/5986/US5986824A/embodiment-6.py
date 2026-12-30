"""Lithography lens for 248 nm, NA 0.75, 1/6, embodiment 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 89.999552  # of the object

ROWS = [  # radius, thickness, index
    (INF, 18.0, 1.508379),  # 1
    (-745.2904, 5.09716, None),
    (2342.00009, 19.125028, 1.508379),
    (-854.70979, 12.825201, None),
    (817.57896, 30.207887, 1.508379),  # 5
    (-414.93378, 10.871081, None),
    (2039.05662, 28.226525, 1.508379),
    (2818.691, 9.454032, None),
    (285.05581, 25.927719, 1.508379),
    (-665.84767, 1.0, None),  # 10
    (767.78583, 18.0, 1.508379),
    (132.37008, 27.955235, None),
    (-236.86721, 15.0, 1.508379),
    (191.25161, 37.928806, None),
    (-791.09721, 15.0, 1.508379),  # 15
    (224.59475, 37.929917, None),
    (-157.04025, 18.0, 1.508379),
    (-1079.53655, 11.826387, None),
    (-294.54443, 30.769347, 1.508379),
    (-201.06562, 2.592464, None),  # 20
    (-9677.04152, 29.267049, 1.508379),
    (-319.51813, 1.00706, None),
    (1962.2397, 39.738084, 1.508379),
    (-283.60825, 1.0, None),
    (695.46761, 31.057099, 1.508379),  # 25
    (-659.58952, 1.0, None),
    (278.17502, 23.575259, 1.508379),
    (601.73767, 1.0, None),
    (179.36905, 39.079209, 1.508379),
    (315.04616, 5.874136, None),  # 30
    (456.40944, 20.0, 1.508379),
    (130.01252, 39.099604, None),
    (-268.44922, 15.0, 1.508379),
    (187.75455, 40.877553, None),
    (-136.60523, 20.0, 1.508379),  # 35
    (-4331.45504, 13.651359, None),
    (-453.60931, 51.999923, 1.508379),
    (-203.41377, 24.843442, None),
    (INF, 10.0, None),
    (INF, 34.378807, 1.508379),  # 40
    (-348.9234, 1.0, None),
    (2057.12906, 29.336095, 1.508379),
    (-580.91177, 1.0, None),
    (496.18013, 18.0, 1.508379),
    (251.86125, 8.953525, None),  # 45
    (310.44638, 58.642212, 1.508379),
    (-467.65134, 1.0, None),
    (259.50668, 31.108896, 1.508379),
    (680.82655, 1.0, None),
    (157.96591, 33.020975, 1.508379),  # 50
    (257.65307, 1.0, None),
    (88.77525, 43.133057, 1.508379),
    (63.07355, 32.135146, None),
    (144.71375, 24.132059, 1.508379),
    (-5976.83822, 1.0, None),  # 55
    (1704.01504, 12.5, 1.508379),
    (55.24015, 1.0, None),
    (49.37543, 30.861956, 1.508379),
    (2613.326, 12.990918, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986824A/embodiment-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
