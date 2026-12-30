"""Lithography lens for 248 nm, NA 0.75, 1/6, embodiment 5. Optiland 0.7.1.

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
DISTANCE = 71.016502  # of the object

ROWS = [  # radius, thickness, index
    (-3338.89001, 33.440578, 1.508379),  # 1
    (-931.2644, 8.077128, None),
    (1245.87524, 18.150612, 1.508379),
    (-744.70563, 11.500645, None),
    (832.60043, 26.814523, 1.508379),  # 5
    (-416.15394, 60.350391, None),
    (384.62746, 21.466492, 1.508379),
    (-587.15594, 1.089732, None),
    (441.01405, 18.0, 1.508379),
    (129.05904, 25.930803, None),  # 10
    (-232.69179, 15.0, 1.508379),
    (183.0579, 36.840682, None),
    (-917.27699, 15.0, 1.508379),
    (238.16579, 36.625151, None),
    (-152.52785, 18.0, 1.508379),  # 15
    (-1046.99539, 12.218797, None),
    (-302.6581, 31.044362, 1.508379),
    (-198.20593, 2.963764, None),
    (-7370.05267, 29.309043, 1.508379),
    (-320.66612, 1.000236, None),  # 20
    (1834.94337, 39.804199, 1.508379),
    (-283.31357, 1.000226, None),
    (702.91397, 31.346751, 1.508379),
    (-632.6115, 1.000595, None),
    (275.26836, 23.703982, 1.508379),  # 25
    (596.24592, 1.05373, None),
    (179.64731, 39.202258, 1.508379),
    (296.1163, 6.058015, None),
    (425.1667, 20.0, 1.508379),
    (129.92978, 39.141856, None),  # 30
    (-264.40669, 15.0, 1.508379),
    (188.84477, 40.71205, None),
    (-137.73996, 20.0, 1.508379),
    (-4161.43153, 13.590591, None),
    (-446.12102, 51.92115, 1.508379),  # 35
    (-205.56137, 24.603102, None),
    (INF, 10.199246, None),
    (-43575.40387, 34.491487, 1.508379),
    (-347.78848, 1.000611, None),
    (1716.00967, 30.282995, 1.508379),  # 40
    (-583.94661, 1.0, None),
    (502.57123, 18.0, 1.508379),
    (251.51241, 9.555855, None),
    (311.10062, 58.377416, 1.508379),
    (-477.56182, 1.020901, None),  # 45
    (255.98196, 32.102703, 1.508379),
    (714.08305, 1.000511, None),
    (161.75319, 32.376955, 1.508379),
    (264.19226, 1.0, None),
    (89.01024, 42.876801, 1.508379),  # 50
    (63.57882, 31.802371, None),
    (155.74622, 23.957055, 1.508379),
    (-4223.48247, 1.000102, None),
    (1653.47339, 12.5, 1.508379),
    (58.83075, 1.0, None),  # 55
    (51.61167, 31.453942, 1.508379),
    (2904.36295, 13.017161, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986824A/embodiment-5")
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
