"""Miniature camera lens, 5 elements, 3.63 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.08649794, -0.01360465, 0.2106143, -1.728106, 7.606057, -19.88381, 31.54501, -29.87138, 15.50235, -3.405623),
    3: (0.5159893, -0.3742858, -1.49042, 15.66564, -62.32724, 145.7249, -213.2905, 191.3685, -96.12243, 20.67931),
    4: (0.9875174, -0.4641731, -1.396205, 17.19896, -69.58586, 163.9847, -241.778, 218.7706, -110.7379, 23.93955),
    5: (-1.10367, 0.0127631, -2.905771, 28.47458, -141.8627, 440.2548, -870.6507, 1065.753, -735.3614, 218.9109),
    6: (-1.0, -0.02345572, -2.564865, 19.87389, -93.2496, 273.5745, -505.7554, 572.1784, -362.1831, 98.68621),
    7: (-1.0, -0.1242622, -0.05128998, -0.577082, 3.180935, -8.388006, 12.763, -11.42003, 5.596458, -1.143),
    8: (0.0, 0.07646192, -0.46823, 1.109443, -2.1903, 2.967309, -2.642098, 1.464422, -0.4520453, 0.05913427),
    9: (-2.295281, 0.07088234, -0.2701391, 0.4258682, -0.4463583, 0.3122519, -0.1161675, 0.01213908, 0.0041022, -0.0009174172),
    10: (21.71846, -0.3537949, 0.2239803, -0.05047134, -0.01415896, 0.01543293, -0.005737179, 0.001142934, -0.0001195857, 5.141248e-06),
    11: (-5.799982, -0.2159761, 0.1903744, -0.1263921, 0.05868501, -0.01854378, 0.003822763, -0.0004833352, 3.346811e-05, -9.505715e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3545, None),  # 1
    (1.3717, 0.6198, 1.544),
    (3.2869, 0.04, None),
    (3.0632, 0.205, 1.671),
    (2.5296, 0.3586, None),  # 5
    (INF, 0.3945, 1.535),
    (INF, 0.3689, None),
    (-4.7497, 0.5605, 1.544),
    (-1.1692, 0.2, None),
    (12.5129, 0.4497, 1.535),  # 10
    (1.101, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.5015, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11947087B2/example-4")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
