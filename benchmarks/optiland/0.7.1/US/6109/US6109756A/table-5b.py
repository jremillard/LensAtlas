"""Lithography system of four mirrors, 13.4 nm, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 749.589157  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (13.341496, 7.39963e-10, 3.1348e-14, -6.23481e-19, 1.131e-23),
    2: (0.0, -1.58741e-09, 4.20408e-14, -2.75394e-18, 6.88212e-23),
    3: (1.860936, 1.0707e-09, 1.27023e-13, -4.45474e-17, 9.65151e-21),
    5: (0.158756, -4.37704e-11, -1.24911e-16, 2.16088e-21, -7.98299e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1014.67649, -100.710099, "mirror"),  # 1
    (INF, 167.308966, "mirror"),
    (354.6471, -148.155383, "mirror"),
    (INF, -265.558278, None),
    (533.67214, 468.91176, "mirror"),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6109756A/table-5b")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
