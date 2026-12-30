"""Lithography lens for 248 nm, NA 0.6, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 100.005  # of the object

ROWS = [  # radius, thickness, index
    (2885.7578, 22.338, 1.50839),  # 1
    (-225.8625, 0.5, None),
    (292.3214, 23.235, 1.50839),
    (-570.9909, 32.507, None),
    (171.9983, 13.2, 1.50839),  # 5
    (102.7355, 15.52, None),
    (247.7947, 13.2, 1.50839),
    (112.8554, 17.339, None),
    (-285.1155, 19.524, 1.50839),
    (184.7278, 30.188, None),  # 10
    (-82.8626, 55.022, 1.50839),
    (-133.2816, 0.5, None),
    (-558.7588, 23.285, 1.50839),
    (-211.8646, 0.5, None),
    (287.9933, 38.933, 1.50839),  # 15
    (-360.6154, 0.5, None),
    (291.9108, 29.232, 1.50839),
    (-1047.2563, 0.5, None),
    (101.2961, 20.417, 1.50839),
    (90.4508, 38.782, None),  # 20
    (-272.8878, 13.2, 1.50839),
    (129.001, 34.605, None),
    (-115.4078, 22.894, 1.50839),
    (-1276.196, 65.482, None),
    (INF, 17.768, None),  # 25
    (-390.0579, 23.653, 1.50839),
    (-217.6774, 0.5, None),
    (5786.7268, 30.606, 1.50839),
    (-324.3366, 0.5, None),
    (528.213, 34.304, 1.50839),  # 30
    (-596.4222, 0.5, None),
    (195.3567, 42.014, 1.50839),
    (1173.4808, 0.5, None),
    (195.05, 30.775, 1.50839),
    (544.8555, 0.5, None),  # 35
    (136.8421, 47.721, 1.50839),
    (209.9488, 11.371, None),
    (4581.9271, 51.322, 1.50839),
    (50.2785, 19.402, None),
    (48.9832, 22.014, 1.50839),  # 40
    (2090.6182, 15.146, None),  # 41
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808814A/example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
