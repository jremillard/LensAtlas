"""Lithography lens for 365 nm, NA 0.615, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 89.000005  # of the object

ROWS = [  # radius, thickness, index
    (1939.55307, 20.0, 1.612652),  # 1
    (281.1139, 10.0, None),
    (449.55943, 35.270328, 1.488581),
    (-297.94975, 0.75, None),
    (218.50353, 33.087008, 1.615481),  # 5
    (-14376.50699, 0.75, None),
    (244.41294, 29.787159, 1.615481),
    (-1864.37795, 2.687228, None),
    (INF, 18.0, 1.612652),
    (118.07733, 18.830325, None),  # 10
    (279.6024, 27.626374, 1.488581),
    (-286.15373, 0.75, None),
    (INF, 15.0, 1.615481),
    (121.77422, 29.691393, None),
    (-167.29133, 15.0, 1.488581),  # 15
    (221.37517, 28.176548, None),
    (-138.14211, 22.69839, 1.615481),
    (-694.99352, 17.324597, None),
    (-185.35363, 22.0, 1.615481),
    (-163.34223, 0.75, None),  # 20
    (-345.59298, 23.0, 1.615481),
    (-212.88125, 0.75, None),
    (837.47091, 26.807371, 1.615481),
    (-592.54078, 0.75, None),
    (459.67736, 31.017354, 1.615481),  # 25
    (-907.11817, 0.75, None),
    (350.77664, 29.961953, 1.615481),
    (-2426.68761, 34.608122, None),
    (306.42564, 31.336383, 1.615481),
    (852.58779, 9.33624, None),  # 30
    (1574.58744, 15.0, 1.612652),
    (153.47868, 32.327949, None),
    (-218.70659, 15.0, 1.474577),
    (223.84681, 32.858042, None),
    (-130.06518, 34.891416, 1.612652),  # 35
    (INF, 11.977743, None),
    (-875.00063, 29.234902, 1.488581),
    (-197.32427, 5.753854, None),
    (INF, 5.75, None),
    (10711.4496, 24.726209, 1.488581),  # 40
    (-362.20077, 0.75, None),
    (1119.16124, 29.083421, 1.615481),
    (-446.033, 0.75, None),
    (406.10622, 36.912931, 1.615481),
    (-582.51787, 10.094086, None),  # 45
    (-343.68, 25.0, 1.612652),
    (405.99622, 3.0, None),
    (419.51179, 30.258707, 1.488581),
    (-821.25172, 0.75, None),
    (290.40653, 31.872997, 1.488581),  # 50
    (5465.29011, 0.75, None),
    (193.15728, 31.609321, 1.488581),
    (704.1195, 0.75, None),
    (123.03501, 37.520745, 1.488581),
    (456.16128, 6.394985, None),  # 55
    (615.85448, 24.530116, 1.612652),
    (75.77168, 19.182042, None),
    (81.95198, 50.514912, 1.615481),
    (798.82187, 24.111595, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5930049A/table-5")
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
