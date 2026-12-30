"""Miniature camera lens, 3 elements, 3.312 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.8714701, 0.00976249, -0.03207688, -0.1631795, 0.3346683, 0.07278352, -1.0074068, -0.47470325, 3.4152905, -3.1633705, -14.253361, 5.6194079, 64.116708, 3.1386975, -154.71176, -1.5838565, 210.54242, -49.254681, -105.14658),
    2: (-0.9000001, -0.03023295, -0.20760347, -0.06072193, -0.2130037, 0.05253407, 0.02422838, -0.03140656, 0.09130447, -0.2380484, 0.36479431, 0.92530303, 0.16338034, 1.3187466, -1.0996687, 0.07820894, 2.6823377, -16.167483, 8.8029072),
    3: (-0.8993694, 0.07041734, -0.65685088, 0.00282485, 1.8052809, 0.28010794, -7.6702322, 0.16190599, 19.863767, -0.50337009, -26.239538, -0.07354199, 14.720314, 2.2548756, 0.40902761, 2.0799604, -5.5642871, -8.6370452, 4.8217456),
    4: (-0.9000005, -0.05637836, -0.77217239, 0.03211432, 2.3896263, 0.00339539, -5.7159604, 0.08306921, 10.353357, 0.03386329, -11.674646, -0.05449995, 6.2741451, -0.11930784, 2.1670653, -0.09071725, -4.4924264, 0.05916245, 1.5916202),
    5: (-0.9693833, -0.140171, -0.88195617, 0.01064477, 0.95719211, 0.0172657, -0.80297213, -0.00067235, 0.40314453, 0.00388345, -0.02324472, 0.00733302, -0.02721805, 0.00632184, -0.00035338, 0.00058318, -0.00054253, -0.00431963, -0.00138795),
    6: (-0.9561964, -0.03479559, -0.36508266, -0.01863131, 0.26961061, 0.03974424, 0.14562228, -4.2299635, 24.186139, -82.263628, 187.43373, -300.18131, 345.61445, -287.81496, 171.95004, -71.871738, 19.956557, -3.3068696, 0.24744736),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.445, 0.791, 1.53114),  # 1
    (-3.395, 0.223, None),
    (-1.56, 0.764, 1.63178),
    (-11.065, 0.234, None),
    (1.703, 0.96, 1.53114),  # 5
    (1.334, 0.396, None),
    (INF, 0.495, 1.52),
    (INF, 0.244, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8054368B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
