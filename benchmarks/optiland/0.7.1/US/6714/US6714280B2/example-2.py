"""Lithography lens of two fluoride crystals for 157 nm, 4 times smaller, NA 0.845. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.15762  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 48.2872  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -8.79898e-08, 3.59244e-12, 5.91607e-17, 3.16405e-20, -7.36952e-24, 8.11124e-28),
    8: (0.0, -8.95806e-08, -2.30112e-12, 1.54804e-16, -4.19179e-20, 3.12122e-24, -9.01202e-29),
    23: (0.0, -2.62649e-08, 4.38764e-12, -1.04523e-16, -2.45661e-20, 2.52084e-24, -1.05467e-28),
    28: (0.0, 3.27267e-08, 2.85388e-12, -1.28836e-17, -5.92171e-21, -4.93099e-25, 2.53467e-29),
    32: (0.0, 3.76371e-08, -1.21844e-12, 4.74856e-18, 1.36631e-21, -6.65549e-26, 1.27013e-30),
    47: (0.0, -2.65725e-08, 8.98623e-13, 7.45799e-18, -1.10623e-21, 4.73185e-26, -2.48824e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (657.3524, 23.8362, 1.5593067),  # 1
    (-224.0596, 1.0015, None),
    (234.4929, 16.9691, 1.5593067),
    (500.0, 5.1384, None),
    (-983.1117, 15.1248, 1.5593067),  # 5
    (188.1002, 16.6472, None),
    (-222.6517, 15.0, 1.5593067),
    (145.2175504123, 35.2367, None),
    (-101.9787, 18.8602, 1.5593067),
    (-200.0698, 1.3585, None),  # 10
    (-200.0, 35.6248, 1.5593067),
    (-182.7643, 0.8522, None),
    (-20993.7187, 52.8709, 1.5593067),
    (-197.8931, 4.6781, None),
    (371.5257, 52.3778, 1.5593067),  # 15
    (-856.4055, 2.2677, None),
    (260.0, 47.0873, 1.5593067),
    (-24434.3105, 1.0, None),
    (142.5276, 52.7398, 1.5593067),
    (820.952, 4.4585, None),  # 20
    (1963.256, 15.0914, 1.65669),
    (156.7628, 22.1711, None),
    (1332.9423369145, 24.9355, 1.65669),
    (102.2461, 36.6848, None),
    (-136.6655, 44.0306, 1.65669),  # 25
    (701.6293, 21.1006, None),
    (-248.2828, 24.2178, 1.65669),
    (-711.7792345526, 1.1184, None),
    (877.4376, 56.6143, 1.5593067),
    (-128.5042, 2.2257, None),  # 30
    (-142.4514, 15.3692, 1.65669),
    (795.9121949667, 8.5287, None),
    (1531.1511, 37.2959, 1.5593067),
    (-323.8663, 1.0, None),
    (650.245, 57.2798, 1.5593067),  # 35
    (-294.613, 5.4385, None),
    (INF, 13.0, None),
    (830.6787, 55.5622, 1.5593067),
    (-293.4513, 5.3586, None),
    (-261.8784, 25.4887, 1.5593067),  # 40
    (-559.8408, 24.3154, None),
    (428.7719, 40.0, 1.5593067),
    (3466.1346, 0.8496, None),
    (319.6772, 40.0, 1.5593067),
    (2065.072, 1.5857, None),  # 45
    (210.5081, 28.0301, 1.5593067),
    (350.3338681764, 13.6556, None),
    (126.5438, 42.5905, 1.5593067),
    (802.7599, 3.8617, None),
    (INF, 60.0, 1.5593067),  # 50
    (INF, 10.224, None),  # 51
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6714280B2/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
