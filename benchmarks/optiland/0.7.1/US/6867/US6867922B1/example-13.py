"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 40
EPD = 1.0  # no value depends on it
DISTANCE = 110.304  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    19: (0.0, 5.037018e-09, 1.095799e-12, -1.919844e-16, 9.264552e-20, -1.693773e-23, 1.302335e-27),
    21: (0.0, 5.898908e-10, -3.30026e-13, 3.428525e-16, -1.77374e-19, 3.958228e-23, -3.245096e-27),
    49: (0.0, -1.190613e-08, -6.346279e-13, -2.514328e-17, -6.781741e-22, -2.825622e-26, 5.127567e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (566.117, 17.071, 1.5602),  # 1
    (-537.616, 0.1, None),
    (297.012, 18.535, 1.5602),
    (-1396.028, 0.1, None),
    (210.121, 20.634, 1.5602),  # 5
    (-2473.292, 0.1, None),
    (208.468, 14.229, 1.5602),
    (102.59, 22.179, None),
    (-464.515, 11.0, 1.5602),
    (158.021, 17.175, None),  # 10
    (-243.314, 11.0, 1.5602),
    (266.77, 15.357, None),
    (-215.829, 23.557, 1.5602),
    (-165.736, 0.187, None),
    (-405.435, 14.47, 1.5602),  # 15
    (-184.258, 0.902, None),
    (138.856, 29.436, 1.5602),
    (-1241.175, 0.159, None),
    (814.292, 12.155, 1.5602),
    (171.534, 30.877, None),  # 20
    (-137.721, 11.0, 1.5602),
    (204.947, 33.998, None),
    (-139.849, 11.0, 1.5602),
    (-1002.418, 13.925, None),
    (-260.84, 19.096, 1.5602),  # 25
    (-173.471, 0.1, None),
    (-3848.952, 39.207, 1.5602),
    (-218.919, 0.1, None),
    (1602.82, 40.346, 1.5602),
    (-320.667, 0.1, None),  # 30
    (211.142, 59.058, 1.5602),
    (-1777.34, 1.773, None),
    (206.544, 28.127, 1.5602),
    (468.888, 14.67, None),
    (759.016, 11.0, 1.5602),  # 35
    (144.572, 46.208, None),
    (-241.701, 11.286, 1.5602),
    (165.416, 39.537, None),
    (-196.712, 11.0, 1.5602),
    (745.364, 7.842, None),  # 40
    (-16420.189, 26.08, 1.5602),
    (-241.902, 0.1, None),
    (652.031, 33.185, 1.5602),
    (-318.59, 47.429, None),
    (354.585, 38.707, 1.5602),  # 45
    (-930.788, 7.713, None),
    (222.294, 32.201, 1.5602),
    (1018.237, 1.352, None),
    (178.026, 38.963, 1.5602),
    (1081.47, 50.36, None),  # 50
    (1050.015, 55.018, 1.5602),
    (-734.877, 29.992, None),  # 52
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867922B1/example-13")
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
