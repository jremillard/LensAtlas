"""Lithography lens with four mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 19
EPD = 1.0  # no value depends on it
DISTANCE = 51.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.093313e-08, 4.522834e-12, -2.018073e-16, 2.267148e-20, -3.670991e-24, 2.228767e-28),
    3: (0.0, 6.511812e-08, -3.723599e-12, 1.013032e-16, -2.501488e-21, 1.383272e-24, -1.154892e-28),
    5: (0.0, 2.476497e-08, -5.194074e-12, 2.934576e-14, -6.771024e-18, 4.483389e-21, -9.723939e-25),
    7: (-0.08634921, 5.766118e-08, 1.400403e-11, 1.171617e-14, -2.406379e-18, 8.068244e-22, -6.319119e-26),
    9: (0.0, 2.476497e-08, -5.194074e-12, 2.934576e-14, -6.771024e-18, 4.483389e-21, -9.723939e-25),
    10: (3.403605, -2.532676e-09, 4.911669e-14, 1.807856e-18, -2.255506e-22, 1.792109e-26, -6.21803e-31),
    13: (-0.5700272, 1.734919e-10, 1.781213e-15, -7.464135e-21, 1.125815e-24, -3.288087e-29, 4.085249e-34),
    14: (0.0, 6.268611e-09, 9.79024e-13, 5.096073e-17, -4.749646e-20, 1.007847e-23, 2.645246e-29),
    16: (-0.9969546, 4.762518e-09, 8.200176e-13, 6.576997e-18, -5.959712e-20, 1.769682e-23, -1.119411e-27),
    18: (0.0, 6.268611e-09, 9.79024e-13, 5.096073e-17, -4.749646e-20, 1.007847e-23, 2.645246e-29),
    21: (0.0, 7.500151e-08, -2.370496e-11, -1.96533e-15, 3.91395e-19, -1.267664e-23, -8.319497e-28),
    23: (0.0, -5.983025e-09, 2.38334e-11, -4.396313e-16, -2.197526e-19, 1.954211e-23, -3.173836e-29),
    24: (0.0, 4.080007e-08, -9.297261e-12, 1.873727e-15, -1.41832e-19, 1.17105e-23, -3.681475e-28),
    26: (0.0, -3.78304e-07, -1.883182e-12, -8.030466e-16, -7.057718e-19, 8.165762e-23, 1.411746e-26),
    28: (0.0, -9.452418e-08, -1.957493e-11, -1.244651e-14, 0.0, -2.398432e-22, -4.378158e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (351.655, 16.754, 1.56),  # 1
    (-8365.385, 1.5, None),
    (200.954, 22.369, 1.56),
    (591.866, 247.671, None),
    (-88.814, 15.0, 1.56),  # 5
    (-402.056, 7.0, None),
    (-151.144, -7.0, "mirror"),
    (-402.056, -15.0, 1.56),
    (-88.814, -240.671, None),
    (1366.187, 349.374, "mirror"),  # 10
    (19831.441, 26.737, 1.56),
    (-735.739, 244.705, None),
    (-566.816, -219.048, "mirror"),
    (-133.579, -14.51, 1.56),
    (-205.618, -1.148, None),  # 15
    (-202.153, 1.148, "mirror"),
    (-205.618, 14.51, 1.56),
    (-133.579, 224.997, None),
    (INF, -4.929, None),
    (-119.907, 20.312, 1.56),  # 20
    (-246.626, 7.094, None),
    (153.705, 24.772, 1.56),
    (-385.679, 18.913, None),
    (97.386, 43.291, 1.56),
    (177.767, 7.651, None),  # 25
    (95.442, 31.717, 1.56),
    (364.058, 6.848, None),
    (103.255, 19.448, 1.56),
    (-1048.656, 33.74, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995918B2/example-19")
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
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
