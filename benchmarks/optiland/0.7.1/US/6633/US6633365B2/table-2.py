"""Lithography lens for 248 nm, NA 0.88, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 59.860116  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    36: (0.0, -1.81334e-09, -3.86127e-13, -2.50729e-17, 3.40803e-21, -9.56332e-25, 1.23696e-28, -1.02868e-32, 3.12692e-37),
    37: (0.0, -2.74792e-09, 5.91295e-13, 1.0146e-17, -6.49406e-21, 1.46673e-24, -1.99948e-28, 1.10641e-32, -1.5314e-37),
    40: (0.0, 7.57298e-09, 1.94318e-13, -1.14312e-17, -3.25024e-22, 8.11964e-26, -7.33478e-30, 3.44978e-34, -5.93551e-39),
    49: (0.135621, -1.32068e-10, -2.54077e-15, -5.20547e-19, 1.00941e-23, -1.04925e-28, -1.0274e-32, 5.10544e-37, -9.0969e-42),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 8.0, 1.50839),  # 1
    (INF, 1.000057, None),
    (1403.48221, 51.631197, 1.50839),
    (-1152.72543, 1.0, None),
    (861.42926, 30.179322, 1.50839),  # 5
    (-400.84453, 1.0, None),
    (495.38628, 28.026479, 1.50839),
    (-562.2323, 14.095688, None),
    (649.18244, 21.280878, 1.50839),
    (-1013.37837, 1.0, None),  # 10
    (3092.07241, 14.0, 1.50839),
    (166.35775, 19.854085, None),
    (-476.81062, 14.0, 1.50839),
    (255.41661, 20.350602, None),
    (-212.20765, 14.0, 1.50839),  # 15
    (435.59405, 23.589033, None),
    (-163.47384, 14.140578, 1.50839),
    (4551.95559, 24.17576, None),
    (-178.92869, 30.049724, 1.50839),
    (-224.97144, 2.988277, None),  # 20
    (-309.81127, 41.276937, 1.50839),
    (-222.7567, 2.872022, None),
    (-1066.67182, 49.550014, 1.50839),
    (-261.20998, 5.06453, None),
    (-1368401.4891, 51.0, 1.50839),  # 25
    (-336.67038, 1.0, None),
    (481.86914, 51.0, 1.50839),
    (-8792.77756, 1.0, None),
    (258.2746, 49.373247, 1.50839),
    (521.24921, 1.706975, None),  # 30
    (180.77301, 35.242789, 1.50839),
    (239.84826, 8.626663, None),
    (298.84455, 24.199673, 1.50839),
    (159.97919, 35.781478, None),
    (2706.72147, 14.0, 1.50839),  # 35
    (143.78515, 56.721169, None),
    (-177.8773, 14.0, 1.50839),
    (808.4838, 34.499414, None),
    (-189.07807, 14.0, 1.50839),
    (-4500.0, 10.651612, None),  # 40
    (-1095.44138, 40.107177, 1.50839),
    (-258.78592, 1.0, None),
    (78415.53819, 43.067991, 1.50839),
    (-378.82882, 5.055203, None),
    (952.62514, 48.910744, 1.50839),  # 45
    (-570.25291, 1.138429, None),
    (506.01529, 50.0, 1.50839),
    (-897.00143, 15.158591, None),
    (-474.45854, 29.0, 1.50839),
    (-540.89354, 7.614732, None),  # 50
    (420.50275, 39.0, 1.50839),
    (3387.32378, 4.903887, None),
    (244.29595, 40.10406, 1.50839),
    (427.65954, 2.382931, None),
    (166.87288, 41.055103, 1.50839),  # 55
    (297.93827, 1.050956, None),
    (181.43794, 38.179053, 1.50839),
    (723.27523, 4.938823, None),
    (1152.71012, 18.33903, 1.50839),
    (132.78132, 1.0, None),  # 60
    (110.72777, 77.251684, 1.50839),
    (1270.40584, 2.5, None),  # 62
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633365B2/table-2")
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
