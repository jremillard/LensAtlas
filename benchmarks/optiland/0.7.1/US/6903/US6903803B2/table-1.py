"""Lithography lens with two diffractive surfaces for 157 nm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.15763  # um
STOP = 32
EPD = 1.0  # no value depends on it
DISTANCE = 55.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.73e-07, -1e-11, 5.58e-16, -3.95e-20, 4.33e-24, -4.53e-28),
    4: (0.0, 4.81e-08, -5.87e-12, 3.7e-16, -8.48e-21, -7.82e-25, 5.5e-29),
    14: (0.0, 1.93e-09, 1.52e-12, 2.66e-17, 7.27e-21, -3.25e-25, 8.37e-29),
    20: (0.0, 8.72e-09, -2.33e-12, 1.21e-16, -9.29e-21, 4.71e-25, -1.11e-29),
    29: (0.0, 1.23e-11, -4.91e-17, -3.34e-21, -8.76e-26, 0.0, 0.0),
    35: (0.0, 4.49e-12, 3.42e-16, -6.35e-23, 8e-26, 0.0, 0.0),
    43: (0.0, 3.93e-09, 3.59e-12, -1.5e-16, -1.99e-20, 5.54e-24, -4.22e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3898.447, 13.306, 1.5593067),  # 1
    (486.711, 16.403, None),
    (-168.587, 23.207, 1.5593067),
    (2227.726, 10.443, None),
    (-327.045, 49.709, 1.5593067),  # 5
    (-215.624, 1.0, None),
    (1696.173, 28.03, 1.5593067),
    (-325.178, 1.0, None),
    (521.134, 32.82, 1.5593067),
    (-419.204, 1.0, None),  # 10
    (171.992, 25.652, 1.5593067),
    (330.412, 4.28, None),
    (139.024, 32.1, 1.5593067),
    (128.269, 10.277, None),
    (183.435, 36.732, 1.5593067),  # 15
    (102.175, 30.874, None),
    (-260.834, 13.139, 1.5593067),
    (420.621, 67.092, None),
    (-97.58, 16.089, 1.5593067),
    (463.064, 26.354, None),  # 20
    (-136.183, 39.289, 1.5593067),
    (-154.619, 1.0, None),
    (-305.514, 34.294, 1.5593067),
    (-143.368, 4.468, None),
    (229.134, 37.386, 1.5593067),  # 25
    (2869.502, 3.441, None),
    (INF, 15.0, 1.5593067),
    (INF, 0.0, 1001.0),
    (-509824.084, 25.911, None),
    (-312.844, 20.257, 1.5593067),  # 30
    (-174441.248, 20.0, None),
    (INF, 32.069, None),
    (INF, 15.0, 1.5593067),
    (INF, 0.0, 1001.0),
    (-702884.42, 34.402, None),  # 35
    (692.885, 30.706, 1.5593067),
    (-744.752, 2.453, None),
    (418.127, 27.577, 1.5593067),
    (40398.612, 1.538, None),
    (155.116, 40.97, 1.5593067),  # 40
    (167.602, 4.018, None),
    (108.981, 38.699, 1.5593067),
    (789.046, 14.481, None),
    (361.204, 35.201, 1.5593067),
    (1755.193, 13.196, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6903803B2/table-1")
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
