"""Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 81.211  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.706794e-08, -5.144019e-12, 6.973326e-17, -7.330968e-21, 7.818988e-25, -1.099803e-29),
    4: (0.0, 3.878903e-09, 7.795334e-12, -6.781754e-16, 5.265168e-20, -3.124244e-24, 7.960469e-29),
    5: (0.0, 8.445174e-09, 3.143938e-11, -2.614011e-14, 2.098089e-17, -1.054713e-20, 2.300997e-24),
    6: (0.0, -2.863861e-09, -5.305438e-15, 1.71713e-18, -3.511472e-23, -1.813806e-28, 5.037276e-32),
    7: (0.0, -3.549063e-09, -1.408264e-13, 1.93176e-19, 5.091573e-23, -4.316781e-27, 8.877331e-32),
    10: (0.0, -5.841539e-09, -2.405096e-13, 4.28889e-18, -7.43479e-22, 2.311772e-26, -5.842989e-31),
    12: (0.0, -5.913583e-09, -4.340165e-14, -1.651705e-17, -1.294295e-22, 1.623655e-26, -3.143454e-30),
    14: (0.0, -8.534527e-08, -8.202426e-12, -7.411706e-16, -1.255475e-20, -2.566756e-24, -3.831608e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2240.555, 47.0, 1.56),  # 1
    (-312.927, 1.0, None),
    (209.677, 34.603, 1.56),
    (-314.137, 150.769, None),
    (-819.717, -140.769, "mirror"),  # 5
    (277.686, 889.917, "mirror"),
    (1806.318, 19.445, 1.56),
    (-583.025, 1.0, None),
    (INF, 73.85, None),
    (197.078, 35.504, 1.56),  # 10
    (879.977, 1.0, None),
    (126.409, 28.494, 1.56),
    (168.675, 98.9, None),
    (121.885, 21.036, 1.56),
    (905.776, 68.84, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995918B2/example-4")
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
