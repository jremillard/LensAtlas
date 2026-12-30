"""Lithography lens with mirrors, 157 nm, NA 0.75, table 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1571  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 34.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (0.0, -8.37113e-11, -2.5111e-14, -1.30822e-18, -6.80466e-23, -1.29779e-27, -6.4605e-32),
    32: (0.0, 2.01937e-08, 2.55796e-13, -1.23108e-18, 1.15629e-21, -1.1044e-25, 4.56621e-30),
    39: (0.0, 1.9234e-08, -3.48224e-13, -2.23569e-17, -3.80011e-22, 5.23462e-26, 2.64881e-30),
    49: (0.0, 9.48304e-08, -3.22641e-11, -2.81077e-14, 8.4401e-17, -7.78064e-20, 2.77302e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (340.25194, 18.0, 1.55971),  # 1
    (-23456.66512, 91.0, None),
    (INF, 427.039664, None),
    (INF, 0.0, None),
    (339.11803, 22.0, 1.55971),  # 5
    (677.92271, 23.0, None),
    (-270.98695, 13.0, 1.55971),
    (-16554.24766, 44.216394, None),
    (-179.26036, 14.0, 1.55971),
    (-499.04921, 16.743922, None),  # 10
    (INF, 1e-05, "mirror"),
    (244.48659, 16.743922, "mirror"),
    (499.04921, 14.0, 1.55971),
    (179.26036, 44.216394, None),
    (16554.24766, 13.0, 1.55971),  # 15
    (270.98695, 23.0, None),
    (-677.92271, 22.0, 1.55971),
    (-339.11803, 0.0, None),
    (INF, 424.039664, None),
    (INF, 48.414185, None),  # 20
    (INF, 60.0, None),
    (INF, 0.0, None),
    (709.73646, 35.0, 1.55971),
    (-405.7015, 1.0, None),
    (232.80755, 20.0, 1.55971),  # 25
    (383.54136, 54.440692, None),
    (-399.49382, 20.0, 1.55971),
    (-455.7682, 1.0, None),
    (-581.98648, 32.0, 1.55971),
    (-449.85046, 13.936275, None),  # 30
    (834.67326, 35.000041, 1.55971),
    (504.57916, 338.825443, None),
    (295.96006, 14.999813, 1.55971),
    (178.17958, 32.488787, None),
    (304.23731, 32.0, 1.55971),  # 35
    (-637.25902, 81.513603, None),
    (INF, -10.1611, None),
    (160.25766, 19.621815, 1.55971),
    (250.377, 43.823508, None),
    (369.18529, 21.0, 1.55971),  # 40
    (-739.90155, 1.0, None),
    (137.71809, 39.719231, 1.55971),
    (762.01416, 15.339626, None),
    (-233.76287, 10.0, 1.55971),
    (-1034.38004, 1.0, None),  # 45
    (151.43369, 35.374148, 1.55971),
    (-21273.43749, 3.512053, None),
    (127.02508, 44.121911, 1.55971),
    (-4741.44116, 12.070337, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665126B2/embodiment-6")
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
