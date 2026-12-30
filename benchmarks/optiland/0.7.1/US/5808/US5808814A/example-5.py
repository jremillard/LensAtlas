"""Lithography lens for 248 nm, NA 0.6, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 109.084  # of the object

ROWS = [  # radius, thickness, index
    (1429.4466, 23.206, 1.50839),  # 1
    (-237.8825, 2.679, None),
    (284.949, 18.564, 1.50839),
    (2543.1908, 0.901, None),
    (182.9345, 22.354, 1.50839),  # 5
    (1843.7771, 0.5, None),
    (156.9109, 13.2, 1.50839),
    (92.2005, 10.95, None),
    (195.368, 13.2, 1.50839),
    (99.6277, 20.263, None),  # 10
    (-205.8066, 13.2, 1.50839),
    (170.3134, 22.789, None),
    (-2041.9105, 13.2, 1.50839),
    (250.8359, 39.135, None),
    (-101.0171, 38.918, 1.50839),  # 15
    (-138.9455, 0.5, None),
    (-371.9355, 21.216, 1.50839),
    (-208.5422, 0.5, None),
    (456.009, 37.838, 1.50839),
    (-334.2789, 0.5, None),  # 20
    (260.2819, 40.62, 1.50839),
    (-571.1082, 0.5, None),
    (253.6973, 22.836, 1.50839),
    (738.8543, 0.5, None),
    (151.1963, 30.931, 1.50839),  # 25
    (103.4086, 33.478, None),
    (-216.0894, 13.2, 1.50839),
    (129.6536, 29.657, None),
    (-140.3622, 15.849, 1.50839),
    (1464.5072, 31.048, None),  # 30
    (INF, 19.657, None),
    (-717.8963, 25.457, 1.50839),
    (-195.6305, 0.5, None),
    (481.0396, 28.1, 1.50839),
    (-570.0658, 0.5, None),  # 35
    (277.7841, 35.703, 1.50839),
    (-762.9426, 17.046, None),
    (-229.4275, 13.2, 1.50839),
    (-390.7874, 0.5, None),
    (300.162, 38.93, 1.50839),  # 40
    (-450.251, 0.5, None),
    (129.3465, 37.088, 1.50839),
    (623.5795, 0.5, None),
    (115.7912, 20.137, 1.50839),
    (153.2106, 14.003, None),  # 45
    (-1346.7279, 35.923, 1.50839),
    (49.8199, 11.44, None),
    (49.6263, 23.992, 1.50839),
    (591.8956, 15.508, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808814A/example-5")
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
