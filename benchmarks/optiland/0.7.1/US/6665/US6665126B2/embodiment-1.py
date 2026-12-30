"""Lithography lens with mirrors, 193 nm, NA 0.7, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 53
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 9.83295e-11, 1.56925e-15, 6.60351e-21),
    15: (0.0, -9.83295e-11, -1.56925e-15, -6.60351e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (534.41573, 16.0, 1.560289),  # 1
    (-2605.52657, 82.0, None),
    (INF, 423.37756, None),
    (INF, 0.0, None),
    (524.0878, 50.0, 1.560289),  # 5
    (903.64667, 44.861212, None),
    (-263.10576, 15.0, 1.560289),
    (-1376.18978, 33.775444, None),
    (-209.43665, 15.0, 1.560289),
    (-400.74819, 12.442047, None),  # 10
    (INF, 1e-05, "mirror"),
    (278.05481, 12.442047, "mirror"),
    (400.74819, 15.0, 1.560289),
    (209.43665, 33.775444, None),
    (1376.18978, 15.0, 1.560289),  # 15
    (263.10576, 44.861212, None),
    (-903.64667, 50.0, 1.560289),
    (-524.0878, 449.719482, None),
    (INF, 0.0, None),
    (INF, 63.77886, None),  # 20
    (367.04203, 39.381898, 1.560289),
    (-813.93537, 12.355245, None),
    (862.20789, 26.902539, 1.560289),
    (-2189.11598, 19.27129, None),
    (-280.32916, 23.514083, 1.560289),  # 25
    (551.01352, 7.025237, None),
    (1073.23821, 46.193223, 1.560289),
    (-393.66672, 1.0, None),
    (942.8633, 31.837703, 1.560289),
    (-734.28385, 17.595477, None),  # 30
    (471.84849, 34.925052, 1.560289),
    (223.3264, 54.276947, None),
    (-238.14826, 16.480387, 1.560289),
    (-432.42551, 1.0, None),
    (846.35305, 38.186692, 1.560289),  # 35
    (-382.59164, 135.289717, None),
    (431.86893, 43.207971, 1.560289),
    (14250.66524, 1.0, None),
    (290.44991, 15.4597, 1.560289),
    (183.43506, 56.245505, None),  # 40
    (-238.71906, 28.322086, 1.560289),
    (-689.3337, 114.792439, None),
    (-429.48801, 28.350285, 1.560289),
    (-258.98856, 1.0, None),
    (398.85931, 39.84141, 1.560289),  # 45
    (230.04262, 11.0, None),
    (324.8164, 49.875208, 1.560289),
    (-854.01841, 1.0, None),
    (221.87147, 18.94221, 1.560289),
    (167.65528, 16.891234, None),  # 50
    (253.72485, 28.225022, 1.560289),
    (7134.26986, 0.790361, None),
    (INF, 5.370968, None),
    (156.41574, 37.458696, 1.560289),
    (425.02539, 13.790057, None),  # 55
    (2532.66232, 21.354413, 1.560289),
    (-487.11572, 0.1, None),
    (-754.17801, 35.849436, 1.560289),
    (117.83998, 10.99619, None),
    (174.6275, 35.656142, 1.560289),  # 60
    (-1054.34644, 0.1, None),
    (110.0526, 64.8204, 1.501436),
    (4815.31686, 0.1, None),
    (241.11586, 26.8469, 1.501436),
    (-465.81838, 14.164338, None),  # 65
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665126B2/embodiment-1")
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
