"""Lithography lens with mirrors, 157 nm, NA 0.75, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 212.4984  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.131e-09, -4.86836e-14, 5.18033e-19, -2.34891e-23, 0.0, 0.0),
    3: (0.0, -1.61517e-07, -1.25518e-12, 1.97882e-16, 5.26274e-21, -6.29521e-25, 0.0),
    6: (0.0, -1.23619e-07, 3.70374e-12, 6.92531e-16, -5.14929e-20, 9.15839e-26, 0.0),
    8: (0.0, -7.87222e-08, -5.25993e-12, 6.65324e-17, -2.77521e-21, -2.07292e-24, 0.0),
    10: (0.0, 2.83109e-08, 1.39256e-12, -1.14067e-16, 1.60286e-22, 0.0, 0.0),
    13: (0.0, 6.81342e-08, -4.96671e-13, 2.11714e-16, -9.2387e-21, 7.74512e-25, 0.0),
    15: (0.0, -3.65549e-08, 3.60552e-12, -3.34833e-16, -5.30167e-20, 0.0, 0.0),
    17: (0.0, -2.4658e-08, 1.69228e-12, 1.62175e-16, -2.27785e-19, 5.70974e-35, 0.0),
    18: (16.818076, 8.20688e-09, -2.48038e-14, -8.45982e-19, 8.17477e-23, -1.96463e-27, 2.43799e-32),
    20: (16.818076, 8.20688e-09, -2.48038e-14, -8.45982e-19, 8.17477e-23, -1.96463e-27, 2.43799e-32),
    22: (16.818076, 8.20688e-09, -2.48038e-14, -8.45982e-19, 8.17477e-23, -1.96463e-27, 2.43799e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (271.184, 55.119, 1.56),  # 1
    (-1813.8535, 292.858, None),
    (311.8049, 27.9307, 1.56),
    (-5255.1075, 1.0, None),
    (152.8546, 25.0365, 1.56),  # 5
    (216.9976, 40.6, None),
    (INF, 11.5638, None),
    (-6722.7061, 18.6098, 1.56),
    (161.3409, 42.0666, None),
    (423.2188, 60.0, 1.56),  # 10
    (-178.2896, 146.6461, None),
    (-744.067, 54.2587, 1.56),
    (-142.1914, 16.5488, None),
    (278.3048, 50.6377, 1.56),
    (2290.2523, 63.5676, None),  # 15
    (-13600.0, 35.323, 1.56),
    (7183.0248, 266.399, None),
    (-951.7953, 30.2109, 1.56),
    (-4911.6877, -30.2109, "mirror"),
    (-951.7953, -226.399, None),  # 20
    (344.7892, 226.399, "mirror"),
    (-951.7953, 30.2109, 1.56),
    (-4911.6877, 10.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473243B1/embodiment-3")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
