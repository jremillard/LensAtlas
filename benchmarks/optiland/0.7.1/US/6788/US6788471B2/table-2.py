"""Lithography lens for 157 nm, NA 0.75, table 2. Optiland 0.7.1.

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
DISTANCE = 42.9432  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -3.40187e-08, -6.38908e-13, 5.96171e-17, -2.74461e-21),
    18: (4.40349, -5.63445e-09, -6.61216e-13, 9.93728e-19, -2.08941e-21),
    54: (0.0, -1.99954e-09, -3.86786e-13, 2.34708e-17, -5.44979e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-174.6035, 7.0, 1.5584),  # 1
    (321.54, 6.3958, None),
    (1194.9899, 18.5952, 1.5584),
    (-205.8222, 0.5, None),
    (1609.4638, 16.7329, 1.5584),  # 5
    (-274.1701, 0.5, None),
    (570.435, 17.3278, 1.5584),
    (-400.5643, 0.5, None),
    (338.8401, 19.5696, 1.5584),
    (-566.1937061908, 0.5, None),  # 10
    (201.4588, 20.6507, 1.5584),
    (107.1093, 23.6421, None),
    (-509.2957, 7.0, 1.5584),
    (165.7732, 21.192, None),
    (-198.6045, 7.0, 1.5584),  # 15
    (227.4791, 31.4588, None),
    (-156.9194, 7.0, 1.5584),
    (-499.3707928011, 9.3437, None),
    (-216.9046, 15.3058, 1.5584),
    (-140.7311, 0.9474, None),  # 20
    (9003.1181, 29.8608, 1.5584),
    (-203.3927, 0.5, None),
    (397.8494, 36.7732, 1.5584),
    (-325.4837, 72.6784, None),
    (171.5806, 31.149, 1.5584),  # 25
    (-4452.8009, 2.7428, None),
    (185.1372, 21.8943, 1.5584),
    (113.4055, 29.1156, None),
    (-304.4895, 7.0, 1.5584),
    (320.8446, 18.1845, None),  # 30
    (-180.9001, 7.0, 1.5584),
    (211.4019, 39.844, None),
    (-113.4193, 7.0775, 1.5584),
    (3227.6629, 12.3152, None),
    (-411.2396, 18.8966, 1.5584),  # 35
    (-173.5699, 0.7069, None),
    (-8314.1361, 35.6647, 1.5584),
    (-218.2659, 0.6914, None),
    (1464.1097, 22.5136, 1.5584),
    (-413.4902, -25.0, None),  # 40
    (INF, 35.8416, None),
    (862.4532, 17.7633, 1.5584),
    (-1051.3889, 0.5, None),
    (454.8759, 34.6186, 1.5584),
    (-413.2828, 16.3664, None),  # 45
    (-221.0089, 31.449, 1.5584),
    (-533.8549, 19.329, None),
    (-321.5987, 18.0032, 1.5584),
    (-220.0639, 0.5008, None),
    (169.701, 29.2723, 1.5584),  # 50
    (436.215, 0.7849, None),
    (133.5588, 27.452, 1.5584),
    (247.3219, 14.4389, None),
    (959.5639741302, 12.1128, 1.5584),
    (415.3065, 0.9617, None),  # 55
    (135.8181, 75.7667, 1.5584),
    (299.6517, 6.1253, None),
    (INF, 3.0, 1.5584),
    (INF, 12.0, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6788471B2/table-2")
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
