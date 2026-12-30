"""Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 115.557292  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.20134e-08, -1.41075e-13, 1.91837e-18, -1.69436e-23),
    19: (0.0, -1.53558e-08, -7.50057e-14, -1.10884e-17, 3.25196e-23),
    26: (0.0, 4.94425e-08, 7.07114e-13, 1.76474e-17, 6.15523e-22),
    29: (0.0, -7.55499e-09, 3.21947e-12, -5.96697e-18, 4.57591e-21),
    32: (0.0, -5.09707e-08, -4.26764e-12, 5.76131e-18, -6.91255e-21),
    35: (0.0, 2.8314e-10, 9.15262e-13, 2.66523e-17, 1.12707e-22),
    37: (0.0, 4.43648e-08, 3.54423e-12, 3.51861e-17, -2.06407e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (637.80078, 35.884968, 1.56),  # 1
    (-384.35892, 264.955326, None),
    (-649.27643, -234.955326, "mirror"),
    (1823.09082, 264.955326, "mirror"),
    (801.77882, 37.945664, 1.56),  # 5
    (-494.28706, 3.445777, None),
    (369.7021, 39.503113, 1.56),
    (-792.94351, 343.865788, None),
    (-1937.5983, -284.229026, "mirror"),
    (155.49061, -12.344063, 1.56),  # 10
    (512.20865, -17.292699, None),
    (227.77903, 17.292699, "mirror"),
    (512.20865, 12.344063, 1.56),
    (155.49061, 314.229026, None),
    (-689.77068, 17.668624, 1.56),  # 15
    (-259.40459, 1.0, None),
    (8014.40173, 18.997331, 1.56),
    (-384.3048, 56.716677, None),
    (-1649.43052, 30.0, 1.56),
    (-393.58799, 164.724808, None),  # 20
    (631.85472, 15.0, 1.56),
    (150.20509, 19.656249, None),
    (538.55887, 15.0, 1.56),
    (1467.74312, 31.821291, None),
    (165.43316, 25.293398, 1.56),  # 25
    (367.95233, 6.929525, None),
    (350.71428, 45.314099, 1.56),
    (-265.00281, 45.939883, None),
    (-222.47865, 20.0, 1.56),
    (-254.36058, 1.0, None),  # 30
    (INF, 14.234702, None),
    (-300.54174, 30.0, 1.56),
    (-831.2028, 1.0, None),
    (202.3955, 41.149482, 1.56),
    (-341.32295, 1.0, None),  # 35
    (135.74819, 60.768405, 1.56),
    (873.19608, 4.92045, None),
    (95.14679, 23.732322, 1.56),
    (382.32196, 4.152784, None),
    (-7890.70221, 15.0, 1.56),  # 40
    (554.20021, 1.823828, None),
    (164.57547, 17.998214, 1.56),
    (21350.595, 6.0, None),  # 43
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7030965B2/table-3")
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
