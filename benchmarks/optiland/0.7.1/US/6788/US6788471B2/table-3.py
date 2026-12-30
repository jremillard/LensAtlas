"""Lithography lens for 157 nm, NA 0.75, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 38.8417  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -4.53266e-08, 1.67151e-12, -4.93581e-18, -1.68355e-21),
    18: (4.40349, 1.38023e-08, -2.44399e-12, 1.81046e-17, -7.23412e-21),
    54: (0.0, -2.95475e-09, -3.47798e-13, 1.98122e-17, -4.57061e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-135.4093, 7.0368, 1.5584),  # 1
    (229.3553, 8.9677, None),
    (-587.1142, 24.1492, 1.5584),
    (-189.7989, 0.5238, None),
    (970.0801, 16.5734, 1.5584),  # 5
    (-192.3938, 0.5, None),
    (529.1899, 14.9339, 1.5584),
    (-311.9989, 0.5, None),
    (349.283, 57.7213, 1.5584),
    (-226.2300125784, 0.5, None),  # 10
    (95.5355, 7.4216, 1.5584),
    (80.078, 28.0759, None),
    (-168.2831, 7.1651, 1.5584),
    (152.9631, 21.9848, None),
    (-509.7405, 7.3791, 1.5584),  # 15
    (170.3994, 30.5973, None),
    (-163.7568, 7.4717, 1.5584),
    (-448.3540921278, 8.7087, None),
    (-191.7537, 15.4691, 1.5584),
    (-132.1552, 0.7751, None),  # 20
    (-3068.5173, 30.2084, 1.5584),
    (-207.2864, 1.7561, None),
    (452.954, 50.9848, 1.5584),
    (-302.0775, 15.0782, None),
    (184.2073, 27.4056, 1.5584),  # 25
    (-852.4844, 2.03, None),
    (193.6735, 20.4756, 1.5584),
    (104.8016, 25.5897, None),
    (-267.6202, 7.0, 1.5584),
    (389.1276, 13.8184, None),  # 30
    (-209.6258, 9.8674, 1.5584),
    (219.3549, 39.3155, None),
    (-112.5355, 7.0498, 1.5584),
    (1428.0917, 12.1163, None),
    (-513.983, 18.8131, 1.5584),  # 35
    (-177.1624, 0.5025, None),
    (-6367.0019, 35.7995, 1.5584),
    (-217.2489, 1.4058, None),
    (10263.8608, 28.1866, 1.5584),
    (-383.6591, 0.1919, None),  # 40
    (INF, 34.5278, None),
    (3132.5342, 14.8348, 1.5584),
    (-826.3717, 5.5342, None),
    (365.226, 38.0908, 1.5584),
    (-371.2824, 15.2812, None),  # 45
    (-210.6493, 8.2553, 1.5584),
    (-403.5697, 16.7168, None),
    (-278.1561, 34.9977, 1.5584),
    (-213.3805, 0.8777, None),
    (170.4222, 28.2159, 1.5584),  # 50
    (474.938, 0.5616, None),
    (135.3877, 27.1639, 1.5584),
    (232.645, 13.7033, None),
    (783.8833581563, 11.5043, 1.5584),
    (406.4696, 0.5322, None),  # 55
    (131.3181, 75.6193, 1.5584),
    (286.5078, 5.6921, None),
    (INF, 3.0, 1.5584),
    (INF, 12.0003, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6788471B2/table-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
