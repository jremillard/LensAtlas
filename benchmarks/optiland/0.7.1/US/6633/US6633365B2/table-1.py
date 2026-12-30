"""Lithography lens for 248 nm, NA 0.89, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 31.664788  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    17: (0.0, 3.74153e-08, 1.39807e-12, 6.02273e-17, 2.89281e-20, -1.09996e-23, 9.66189e-28, 0.0),
    21: (0.0, -8.26617e-10, 1.52893e-13, 1.05637e-18, 9.04672e-24, 3.26047e-26, 1.78192e-31, -6.56718e-35),
    34: (0.0, -2.17828e-09, -1.99483e-13, -3.46439e-17, -8.16535e-22, -1.43334e-25, 2.29911e-29, 1.64178e-33),
    35: (0.0, 8.91861e-09, -3.59788e-13, 2.18558e-17, 6.33586e-21, 3.17617e-25, -9.14859e-29, 3.92754e-33),
    36: (0.0, -3.98482e-09, -3.75195e-13, 6.0948e-17, 1.78686e-20, 1.1208e-25, 1.41732e-28, -3.14821e-32),
    37: (0.0, -7.41662e-10, 6.03176e-13, 9.9626e-18, -5.00372e-21, 2.74589e-24, -1.7361e-28, -5.56996e-33),
    40: (0.0, 6.66892e-09, 8.34628e-14, -9.05999e-18, 2.75733e-22, 5.77535e-26, -7.00442e-30, 2.29827e-34),
    45: (0.0, -1.08661e-12, -1.1599e-14, 2.52101e-19, -3.26093e-23, 2.49918e-27, -8.26218e-32, 1.0589e-36),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 8.0, 1.50839),  # 1
    (INF, 2.35532, None),
    (-1827.22708, 17.664657, 1.50839),
    (-436.06541, 1.000136, None),
    (-658.39254, 19.840462, 1.50839),  # 5
    (-366.04498, 1.987632, None),
    (632.2453, 28.789242, 1.50839),
    (-230.21868, 1.0, None),
    (746.67387, 23.387796, 1.50839),
    (-347.51785, 1.0, None),  # 10
    (-577.40909, 14.0, 1.50839),
    (192.32222, 16.483492, None),
    (-377.23568, 14.0, 1.50839),
    (385.99461, 19.137169, None),
    (-162.14317, 14.0, 1.50839),  # 15
    (419.25972, 18.615775, None),
    (-211.19874, 14.019437, 1.50839),
    (1560.80134, 30.818682, None),
    (-176.14016, 30.090705, 1.50839),
    (-227.90224, 2.944573, None),  # 20
    (-325.56504, 41.299164, 1.50839),
    (-207.87392, 2.310847, None),
    (-814.49441, 53.118722, 1.50839),
    (-254.06189, 1.0, None),
    (-22205.61483, 51.0, 1.50839),  # 25
    (-359.57299, 1.0, None),
    (361.32067, 51.0, 1.50839),
    (8019.3368, 1.0, None),
    (267.98451, 50.68102, 1.50839),
    (760.94438, 3.651342, None),  # 30
    (199.92054, 35.657146, 1.50839),
    (233.72917, 9.365299, None),
    (277.47625, 24.726155, 1.50839),
    (162.70945, 36.940676, None),
    (-4602.19163, 14.0, 1.50839),  # 35
    (154.09821, 55.54684, None),
    (-163.09868, 14.0, 1.50839),
    (721.3971, 36.502361, None),
    (-169.78783, 14.0, 1.50839),
    (-72641.42689, 13.483698, None),  # 40
    (-576.34104, 38.438778, 1.50839),
    (-221.09486, 1.0, None),
    (-11327.06579, 41.353623, 1.50839),
    (-363.414, 3.793818, None),
    (1079.6564, 48.373958, 1.50839),  # 45
    (-534.19578, 1.0, None),
    (417.61955, 49.0, 1.50839),
    (-1423.09713, 16.111594, None),
    (-535.805, 30.0, 1.50839),
    (-684.32388, 5.23116, None),  # 50
    (349.92079, 39.0, 1.50839),
    (1486.19304, 2.993584, None),
    (256.84706, 38.713118, 1.50839),
    (514.79368, 1.166541, None),
    (173.82425, 39.899826, 1.50839),  # 55
    (316.44413, 1.068326, None),
    (163.5187, 38.288622, 1.50839),
    (487.23542, 4.822898, None),
    (704.03874, 18.915187, 1.50839),
    (184.30485, 1.0, None),  # 60
    (144.83885, 81.380761, 1.50839),
    (278.38803, 0.5, 1.38),  # 62
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6633365B2/table-1")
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
