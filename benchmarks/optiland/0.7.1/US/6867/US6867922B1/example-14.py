"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 30
EPD = 1.0  # no value depends on it
DISTANCE = 90.862  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-9.872706, 6.624928e-08, -9.29237e-12, 3.284321e-16, -3.612644e-20, 5.160574e-24, -2.667799e-28),
    8: (1.812763, 1.1075e-07, -1.441387e-11, -1.675187e-15, -4.421521e-20, 4.516444e-23, -3.633179e-27),
    13: (-4.06755, 1.555436e-08, -7.163034e-13, -1.829797e-17, 3.589327e-22, 8.977418e-26, -3.648511e-30),
    43: (0.01776067, -6.163923e-08, -6.499724e-12, -8.076654e-16, 8.476241e-20, -3.474625e-23, 4.982009e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-370.53, 21.483, 1.5602),  # 1
    (-142.32, 0.7, None),
    (254.109, 40.989, 1.5602),
    (-491.334, 0.7, None),
    (671.37, 13.168, 1.5602),  # 5
    (120.679, 17.806, None),
    (-2878.732, 11.0, 1.5602),
    (207.692, 19.442, None),
    (-226.107, 11.0, 1.5602),
    (598.193, 36.591, None),  # 10
    (1696.365, 30.694, 1.5602),
    (-178.497, 0.7, None),
    (512.692, 34.956, 1.5602),
    (-214.839, 0.7, None),
    (100.024, 44.492, 1.5602),  # 15
    (83.268, 29.872, None),
    (-685.024, 11.0, 1.5602),
    (115.416, 28.694, None),
    (-106.31, 11.0, 1.5602),
    (318.691, 24.612, None),  # 20
    (583.818, 26.017, 1.5602),
    (-187.014, 0.7, None),
    (389.332, 23.3, 1.5602),
    (-331.767, 0.7, None),
    (251.245, 23.158, 1.5602),  # 25
    (-527.903, 8.754, None),
    (-253.401, 11.0, 1.5602),
    (235.832, 31.681, None),
    (-131.657, 11.0, 1.5602),
    (873.306, 18.89, None),  # 30
    (-516.228, 44.528, 1.5014),
    (-194.523, 21.344, None),
    (1486.546, 45.31, 1.5014),
    (-226.607, 11.999, None),
    (441.694, 35.011, 1.5014),  # 35
    (-629.429, 0.7, None),
    (135.24, 46.482, 1.5014),
    (450.927, 0.7, None),
    (120.725, 28.158, 1.5602),
    (189.713, 16.567, None),  # 40
    (1257.096, 31.621, 1.5602),
    (76.1, 3.049, None),
    (80.0, 47.0, 1.5602),
    (820.473, 31.87, None),  # 44
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867922B1/example-14")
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
