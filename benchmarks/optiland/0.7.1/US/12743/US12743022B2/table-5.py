"""Lithography lens for the i-line, 1:1, large field, design N344a. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.3655  # um
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 66.365  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.865767e-08, -1.676923e-11, -1.780786e-16, 1.7918e-19, -2.730495e-23, 1.396583e-27),
    4: (0.0, 1.477249e-07, -3.7935e-11, 1.545914e-15, 9.815092e-20, -1.12048e-23, 2.974752e-28),
    6: (0.0, -2.970278e-07, 4.747555e-11, -4.137536e-15, 3.652948e-19, -2.909069e-23, 1.237502e-27),
    7: (0.0, -4.029114e-07, 4.815137e-11, 2.983414e-15, -1.759165e-18, 2.561074e-22, -1.281065e-26),
    9: (0.0, 1.507906e-07, -1.584248e-11, 8.832833e-16, 5.232436e-20, -9.661947e-24, 7.970738e-28),
    13: (0.0, 2.119515e-08, -3.529856e-13, 3.632528e-16, -4.860291e-20, 2.514316e-24, -4.97508e-29),
    16: (0.0, 3.831308e-08, 1.19422e-12, 3.596652e-17, 1.645053e-21, -7.774899e-26, 2.819935e-30),
    18: (0.0, -3.831308e-08, -1.19422e-12, -3.596652e-17, -1.645053e-21, 7.774899e-26, -2.819935e-30),
    21: (0.0, -2.119515e-08, 3.529856e-13, -3.632528e-16, 4.860291e-20, -2.514316e-24, 4.97508e-29),
    25: (0.0, -1.507906e-07, 1.584248e-11, -8.832833e-16, -5.232436e-20, 9.661947e-24, -7.970738e-28),
    27: (0.0, 4.029114e-07, -4.815137e-11, -2.983414e-15, 1.759165e-18, -2.561074e-22, 1.281065e-26),
    28: (0.0, 2.970278e-07, -4.747555e-11, 4.137536e-15, -3.652948e-19, 2.909069e-23, -1.237502e-27),
    30: (0.0, -1.477249e-07, 3.7935e-11, -1.545914e-15, -9.815092e-20, 1.12048e-23, -2.974752e-28),
    33: (0.0, 3.865767e-08, 1.676923e-11, 1.780786e-16, -1.7918e-19, 2.730495e-23, -1.396583e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-199.533, 15.802, 1.474477),  # 1
    (-126.741, 1.533, None),
    (848.271, 36.096, 1.474477),
    (-367.658, 19.01, None),
    (407.5, 21.07, 1.474477),  # 5
    (4053.676, 85.043, None),
    (-187.8, 18.098, 1.474477),
    (123.553, 64.319, None),
    (356.148, 11.492, 1.474477),
    (463.241, 39.181, None),  # 10
    (-108.121, 7.128, 1.619068),
    (1824.505, 1.404, None),
    (1376.122, 44.363, 1.474477),
    (-157.381, 4.552, None),
    (443.299, 56.019, 1.474477),  # 15
    (-163.323, 0.498, None),
    (INF, 0.498, None),
    (163.323, 56.019, 1.474477),
    (-443.299, 4.552, None),
    (157.381, 44.363, 1.474477),  # 20
    (-1376.122, 1.404, None),
    (-1824.505, 7.128, 1.619068),
    (108.121, 39.181, None),
    (-463.241, 11.492, 1.474477),
    (-356.148, 64.319, None),  # 25
    (-123.553, 18.098, 1.474477),
    (187.8, 85.043, None),
    (-4053.676, 21.07, 1.474477),
    (-407.5, 19.01, None),
    (367.658, 36.096, 1.474477),  # 30
    (-848.271, 1.533, None),
    (126.741, 15.802, 1.474477),
    (199.533, 66.365, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12743022B2/table-5")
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
