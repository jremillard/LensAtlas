"""Lithography lens for 248 nm, NA 0.65, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 32  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 94.486  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.46754, -8.951376e-09, -2.28521e-12, 3.324945e-16, 2.628948e-20, 4.673713e-24),
    4: (0.0, -5.978443e-09, -1.682938e-12, 7.47867e-16, -1.459628e-20, 4.074521e-24),
    9: (0.0, -2.123929e-08, 1.529902e-11, 2.095313e-15, -9.109944e-19, 1.128762e-23),
    10: (-0.2064869, -1.153015e-08, 1.122575e-11, 1.126785e-15, -1.300266e-18, 1.052897e-22),
    20: (0.0, 2.186523e-09, 9.742324e-14, 4.753496e-18, 6.448689e-23, 8.837182e-27),
    35: (0.0, -7.203429e-10, 3.483951e-15, -3.090615e-19, -3.685641e-24, 1.334447e-29),
    47: (0.0, 1.133753e-09, -6.956249e-14, 3.46624e-16, -9.83408e-22, 2.247095e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (337.003, 22.211, 1.5085),  # 1
    (-355.093, 0.1, None),
    (292.157, 21.149, 1.5085),
    (-560.057, 0.1, None),
    (521.242, 20.968, 1.5085),  # 5
    (76436.568, 14.385, None),
    (818.454, 16.035, 1.5085),
    (97.9, 17.606, None),
    (-1467.092, 11.428, 1.5085),
    (142.71, 26.02, None),  # 10
    (-212.403, 11.196, 1.5085),
    (353.41, 20.216, None),
    (-134.21, 11.24, 1.5085),
    (-1002.862, 12.039, None),
    (-236.025, 15.914, 1.5085),  # 15
    (-156.795, 0.204, None),
    (779.273, 35.407, 1.5085),
    (-209.072, 0.1, None),
    (-1786.188, 23.88, 1.5085),
    (-273.517, 0.1, None),  # 20
    (826.67, 19.962, 1.5085),
    (-782.423, 9.552, None),
    (183.291, 33.305, 1.5085),
    (864.185, 1.121, None),
    (189.56, 33.969, 1.5085),  # 25
    (115.05, 59.543, None),
    (-247.564, 11.8, 1.5085),
    (180.291, 32.382, None),
    (-141.987, 11.8, 1.5085),
    (1634.805, 38.291, None),  # 30
    (-432.625, 19.18, 1.5085),
    (-225.869, 43.366, None),
    (-5580.889, 36.257, 1.5085),
    (-251.752, 0.1, None),
    (656.21, 28.234, 1.5085),  # 35
    (-1123.439, 11.355, None),
    (476.442, 32.359, 1.5085),
    (-1813.445, 21.067, None),
    (285.017, 37.448, 1.5085),
    (3204.814, 0.415, None),  # 40
    (153.457, 38.178, 1.5085),
    (357.667, 0.1, None),
    (144.612, 27.813, 1.5085),
    (279.653, 12.152, None),
    (1408.031, 15.899, 1.5085),  # 45
    (83.926, 28.089, None),
    (98.536, 31.98, 1.5085),
    (-5814.32, 39.499, None),  # 48
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621555B1/example-5")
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
