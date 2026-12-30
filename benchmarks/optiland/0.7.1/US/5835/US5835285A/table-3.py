"""Lithography lens for 365 nm, NA 0.57, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 98.09086  # of the object

ROWS = [  # radius, thickness, index
    (715.79825, 18.01962, 1.66638),  # 1
    (257.11993, 8.0, None),
    (402.81202, 34.43806, 1.53627),
    (-298.91362, 0.5, None),
    (200.0, 36.31512, 1.53627),  # 5
    (-811.20841, 0.5, None),
    (202.30081, 36.0, 1.53627),
    (-912.77876, -0.24598, None),
    (-3000.0, 13.0, 1.66638),
    (100.16757, 19.34714, None),  # 10
    (515.50992, 21.86239, 1.53627),
    (-211.08983, 3.71513, None),
    (-334.85048, 13.0, 1.53627),
    (119.28367, 24.34073, None),
    (-124.53825, 13.0, 1.53627),  # 15
    (196.56654, 35.64064, None),
    (-122.83913, 15.61439, 1.53627),
    (-2000.0, 15.0, None),
    (-319.01403, 30.58806, 1.53627),
    (-192.9579, 0.5, None),  # 20
    (-1320.53, 30.55054, 1.53627),
    (-229.09627, 0.5, None),
    (1670.416, 31.3396, 1.53627),
    (-355.67749, 0.5, None),
    (505.94351, 31.10739, 1.53627),  # 25
    (-669.94239, 0.5, None),
    (272.78755, 29.82671, 1.53627),
    (-11188.962, 0.5, None),
    (205.32433, 25.0, 1.53627),
    (156.91075, 68.35861, None),  # 30
    (170.8186, 25.0, 1.53627),
    (119.41166, 25.17539, None),
    (-221.51521, 13.0, 1.66638),
    (3749.279, 7.91441, None),
    (-299.53056, 13.0, 1.66638),  # 35
    (360.79756, 3.7531, None),
    (434.45763, 13.0, 1.53627),
    (643.56408, 18.53967, None),
    (-6417.333, 20.0, 1.66638),
    (300.16308, 3.46004, None),  # 40
    (329.77719, 33.29191, 1.53627),
    (-264.12523, 0.5, None),
    (804.85248, 21.76952, 1.53627),
    (-784.29788, 0.5, None),
    (273.73159, 34.87065, 1.53627),  # 45
    (-325.58814, 8.19653, None),
    (-214.52517, 20.0, 1.66638),
    (-405.91293, 0.5, None),
    (396.09997, 27.62592, 1.53627),
    (-579.80514, 0.5, None),  # 50
    (115.71351, 24.82664, 1.53627),
    (255.3458, 0.5, None),
    (104.86226, 29.80517, 1.53627),
    (211.50003, 2.86446, None),
    (312.255, 13.0, 1.66638),  # 55
    (66.11566, 7.67289, None),
    (76.78058, 29.80077, 1.53627),
    (-437.18968, 2.41289, None),
    (-324.3204, 20.4225, 1.53627),
    (2434.447, 22.68864, None),  # 60
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835285A/table-3")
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
