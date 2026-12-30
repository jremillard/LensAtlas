"""Lithography lens for 157 nm, NA 0.83, table 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 65.0449  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.33458e-07, 4.51141e-12, -2.58854e-16, 1.30846e-20, -5.20101e-25),
    5: (0.0, -2.4359e-08, 4.31037e-13, -1.72011e-17, 4.5315e-22, -1.21226e-26),
    16: (0.0, -6.80307e-08, -3.35778e-12, -4.5654e-17, 5.728e-21, 1.26855e-25),
    20: (0.0, -1.15317e-08, -1.41463e-12, -3.08424e-16, -2.58539e-20, 6.63253e-25),
    25: (0.0, -3.20249e-08, 3.63964e-13, -3.00735e-17, 4.95364e-22, -2.3984e-26),
    51: (0.0, 1.07948e-08, -3.5984e-13, -1.14407e-18, 1.14964e-21, -5.88501e-26),
    53: (0.0, -1.81289e-08, 2.51586e-12, -4.0892e-16, -3.10463e-20, 2.82402e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1166.9632, 13.0, 1.5593067),  # 1
    (177.6303051511, 37.4852, None),
    (-110.6154, 50.0, 1.5593067),
    (-379.5865, 1.0258, None),
    (-974.582878528, 49.6611, 1.5593067),  # 5
    (-192.7764, 1.0, None),
    (1085.7793, 39.9684, 1.5593067),
    (-428.5313, 1.0, None),
    (541.8291, 36.0919, 1.5593067),
    (-922.7317, 82.7788, None),  # 10
    (378.2576, 33.7172, 1.5593067),
    (-1015.4605, 1.0, None),
    (160.0, 45.7237, 1.5593067),
    (370.3756, 7.012, None),
    (1131.6743, 14.3093, 1.5593067),  # 15
    (157.3403192435, 14.7161, None),
    (INF, 13.0, 1.65669),
    (124.3671, 42.8662, None),
    (-142.5635, 50.0, 1.5593067),
    (-200.0, 6.4821, None),  # 20
    (-130.293, 33.0, 1.65669),
    (11238.6244, 19.2395, None),
    (-146.8338, 50.0, 1.65669),
    (-5818.0478, 5.6922, None),
    (-1736.2618282837, 32.0684, 1.5593067),  # 25
    (-218.7197, 1.2053, None),
    (1161.4214, 48.7242, 1.5593067),
    (-263.2865, 1.0, None),
    (2425.7148, 38.8974, 1.5593067),
    (-328.5519, 1.0, None),  # 30
    (-408.1574, 21.9417, 1.65669),
    (299.7816, 20.2539, None),
    (321.5454, 48.791, 1.5593067),
    (-1094.8316, 1.0, None),
    (340.7458, 59.0261, 1.5593067),  # 35
    (-461.4745, 9.0836, None),
    (-332.8659, 21.9417, 1.65669),
    (359.7088, 1.0583, None),
    (361.4592, 53.818, 1.5593067),
    (-458.2498, 5.0, None),  # 40
    (INF, 31.8961, None),
    (-351.3206, 22.2238, 1.65669),
    (340.5025, 3.9379, None),
    (387.1695, 54.17, 1.5593067),
    (-384.8732, 1.0, None),  # 45
    (302.2703, 47.0, 1.5593067),
    (1104.796, 4.6463, None),
    (212.0535, 45.0, 1.5593067),
    (388.2518, 1.7041, None),
    (146.4795, 50.0, 1.5593067),  # 50
    (703.7693888467, 5.7202, None),
    (135.5815, 38.2164, 1.5593067),
    (313.9254175993, 6.8613, None),
    (-2622.2061, 50.0, 1.5593067),
    (INF, 9.0, None),  # 55
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6556353B2/table-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
