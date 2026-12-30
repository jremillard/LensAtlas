"""Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 105.91377  # of the object

ROWS = [  # radius, thickness, index
    (723.70616, 28.0, 1.50839),  # 1
    (-571.49375, 1.98414, None),
    (-8427.42, 20.0, 1.50839),
    (324.06902, 8.06076, None),
    (360.49965, 28.0, 1.50839),  # 5
    (-432.97519, 1.01484, None),
    (397.09644, 27.0, 1.50839),
    (-826.03537, 0.88781, None),
    (214.74356, 31.0, 1.50839),
    (110.51666, 24.0375, None),  # 10
    (229.41181, 26.0, 1.50839),
    (-396.60684, 1.12963, None),
    (-1014.38, 17.0, 1.50839),
    (137.92108, 18.76756, None),
    (-418.59453, 12.9, 1.50839),  # 15
    (138.9055, 26.88587, None),
    (-133.71351, 15.0, 1.50839),
    (561.20342, 52.51989, None),
    (1381.31, 35.0, 1.50839),
    (-188.68876, 14.8549, None),  # 20
    (-134.03581, 22.8, 1.50839),
    (-198.68592, 2.89585, None),
    (-3029.37, 27.0, 1.50839),
    (-333.96362, 2.88769, None),
    (905.64444, 28.0, 1.50839),  # 25
    (-611.80428, 2.47699, None),
    (254.70879, 30.0, 1.50839),
    (3936.53, 1.6192, None),
    (239.51669, 31.0, 1.50839),
    (-1238.94, 5.60156, None),  # 30
    (-2379.42, 21.0, 1.50839),
    (150.42879, 9.7351, None),
    (209.20275, 16.9916, 1.50839),
    (149.68297, 31.54706, None),
    (-199.55198, 15.90229, 1.50839),  # 35
    (341.763, 41.18, None),
    (INF, 16.52389, None),
    (-170.753, 18.0, 1.50839),
    (-3700.61, 6.28293, None),
    (-1025.75, 23.0, 1.50839),  # 40
    (-212.37919, 1.14438, None),
    (-3009.97, 23.0, 1.50839),
    (-312.33647, 2.89661, None),
    (401.05778, 37.0, 1.50839),
    (-361.42967, 12.47918, None),  # 45
    (-231.65257, 27.0, 1.50839),
    (-319.51171, 1.23912, None),
    (355.64919, 25.0, 1.50839),
    (3678.53, 4.82925, None),
    (177.43453, 32.0, 1.50839),  # 50
    (553.98339, 3.26768, None),
    (137.68248, 39.9, 1.50839),
    (330.86342, 9.82671, None),
    (587.42747, 23.0, 1.50839),
    (81.23164, 7.04896, None),  # 55
    (93.74477, 71.0, 1.50839),
    (1555.43, 28.96856, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6104544A/embodiment-6")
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
