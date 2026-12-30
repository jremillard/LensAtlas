"""Lithography lens for 157 nm, NA 0.82, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 49.0027  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.2838e-07, 1.47277e-11, -1.30058e-15, 1.28064e-19, -7.3917e-24),
    5: (0.0, -5.49861e-08, 2.09715e-12, -1.20561e-16, 5.79847e-21, -2.02391e-25),
    16: (0.0, -5.64051e-08, -4.2814e-12, -1.91521e-16, -5.03997e-21, -2.06507e-25),
    20: (0.0, -7.90936e-09, 2.9322e-12, -3.42737e-16, -1.82036e-20, -1.51282e-24),
    25: (0.0, -4.38752e-08, 1.0689e-12, -5.19567e-17, 1.67942e-21, -4.80066e-26),
    47: (0.0, 4.21052e-08, -2.68961e-13, 4.25981e-17, -9.44829e-22, 9.58713e-26),
    49: (0.0, -2.60476e-08, -2.45839e-12, -9.81701e-16, 4.09695e-21, 3.33675e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-651.4672, 13.0, 1.5593067),  # 1
    (196.7214404731, 21.6151, None),
    (-110.0, 49.9993, 1.5593067),
    (-2500.0, 1.0, None),
    (-184501.8450184502, 46.9803, 1.5593067),  # 5
    (-201.4467, 1.0, None),
    (-1922.8315, 30.6714, 1.5593067),
    (-271.1975, 1.0, None),
    (508.9911, 36.4902, 1.5593067),
    (-574.2044, 55.7956, None),  # 10
    (895.2837, 32.4709, 1.5593067),
    (-458.1257, 1.0, None),
    (266.6754, 46.8959, 1.5593067),
    (915.2035, 1.0, None),
    (175.9242, 49.9504, 1.5593067),  # 15
    (138.1599035091, 15.4504, None),
    (INF, 13.0, 1.65669),
    (124.7711, 28.1255, None),
    (-117.9102, 50.0, 1.5593067),
    (-200.0, 5.6946, None),  # 20
    (-146.757, 30.0, 1.65669),
    (1067.4538, 39.0891, None),
    (-229.346, 50.0, 1.65669),
    (1008.2204, 4.0037, None),
    (972.025117129, 47.4643, 1.5593067),  # 25
    (-206.0879, 10.0572, None),
    (1092.637, 53.2867, 1.5593067),
    (-218.2017, 1.0, None),
    (-467.9204, 20.0, 1.65669),
    (346.0346, 1.0, None),  # 30
    (273.4143, 44.1478, 1.5593067),
    (-1673.6551, 1.0, None),
    (309.1394, 51.7187, 1.5593067),
    (-450.9566, 8.2655, None),
    (-314.0034, 20.0, 1.65669),  # 35
    (2022.0764, 13.2775, None),
    (INF, 23.3438, None),
    (-488.5262, 20.2571, 1.65669),
    (335.5696, 1.0, None),
    (330.4692, 41.7072, 1.5593067),  # 40
    (-821.3865, 1.0, None),
    (250.0, 41.9068, 1.5593067),
    (1080.8488, 23.7787, None),
    (192.507, 40.0, 1.5593067),
    (615.8599, 1.0, None),  # 45
    (169.4237, 49.8065, 1.5593067),
    (698.2362552193, 1.0, None),
    (108.6565, 43.9455, 1.5593067),
    (237.8455003199, 7.8016, None),
    (-2721.0405, 50.0, 1.5593067),  # 50
    (INF, 9.0, None),  # 51
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6556353B2/table-1")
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
