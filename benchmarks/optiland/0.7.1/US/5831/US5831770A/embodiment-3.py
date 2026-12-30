"""Lithography lens for 248 nm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 36
EPD = 1.0  # no value depends on it
DISTANCE = 95.003  # of the object

ROWS = [  # radius, thickness, index
    (844.6716, 10.0, 1.50839),  # 1
    (337.4058, 6.889, None),
    (759.113, 22.831, 1.50839),
    (-262.0553, 1.0, None),
    (217.6427, 26.603, 1.50839),  # 5
    (-534.9914, 1.0, None),
    (183.8843, 29.857, 1.50839),
    (111.4376, 10.28, None),
    (193.5337, 16.931, 1.50839),
    (115.6829, 16.544, None),  # 10
    (245.169, 10.0, 1.50839),
    (127.6105, 21.019, None),
    (-190.1592, 10.0, 1.50839),
    (283.0702, 24.86, None),
    (-104.8898, 10.0, 1.50839),  # 15
    (-1001.146, 13.747, None),
    (-222.1635, 20.324, 1.50839),
    (-143.89, 1.0, None),
    (7821.822, 29.083, 1.50839),
    (-237.2346, 1.0, None),  # 20
    (824.8234, 36.685, 1.50839),
    (-255.2286, 1.0, None),
    (293.9218, 37.474, 1.50839),
    (-509.726, 1.0, None),
    (183.502, 20.352, 1.50839),  # 25
    (292.6125, 1.235, None),
    (134.6489, 15.13, 1.50839),
    (129.1992, 17.518, None),
    (188.6116, 10.0, 1.50839),
    (106.797, 33.285, None),  # 30
    (-183.1446, 10.0, 1.50839),
    (181.7448, 30.305, None),
    (-109.9511, 10.0, 1.50839),
    (2233.067, 27.463, None),
    (-293.9313, 16.646, 1.50839),  # 35
    (-195.3848, 18.794, None),
    (-949.143, 29.121, 1.50839),
    (-188.4842, 1.0, None),
    (556.441, 25.449, 1.50839),
    (-538.4374, 1.0, None),  # 40
    (273.3248, 33.195, 1.50839),
    (-1188.618, 21.595, None),
    (-226.4034, 18.0, 1.50839),
    (-416.9794, 1.0, None),
    (6123.337, 28.673, 1.50839),  # 45
    (-288.386, 1.0, None),
    (134.0866, 33.282, 1.50839),
    (388.5834, 1.0, None),
    (126.7031, 23.372, 1.50839),
    (224.8492, 14.307, None),  # 50
    (1302.616, 48.207, 1.50839),
    (51.4547, 13.419, None),
    (49.0853, 25.059, 1.50839),
    (524.5056, 16.467, None),  # 54
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831770A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
