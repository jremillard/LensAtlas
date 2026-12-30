"""Miniature camera lens, 5 elements, 2.68 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.03166508, 0.06175063, -0.5484121, 1.218451, -1.211958, 0.001501062, 0.0, 0.0, 0.0),
    3: (0.0, -0.1858009, -0.07483854, -0.1927776, -0.1363446, 0.5828685, -0.4717217, 0.0, 0.0, 0.0),
    4: (0.0, -0.3877875, 0.2171191, -1.743992, 2.751087, -1.09987, -0.1661424, 0.0, 0.0, 0.0),
    5: (0.0, -0.2738824, 0.6335431, -1.346926, 1.426215, -0.7857791, 0.1835678, 0.0, 0.0, 0.0),
    6: (0.0, -0.3225875, 1.331739, -1.189293, -0.9369386, 2.794655, -2.247615, 0.6375, 0.0, 0.0),
    7: (-4.039101, -0.6226708, 1.709956, -2.912531, 3.246003, -1.951271, 0.469924, 0.004839694, 0.0, 0.0),
    8: (-1.0, 0.2638937, -0.1228668, -0.5562261, 0.9752468, -0.760877, 0.2893807, -0.04291428, 0.0, 0.0),
    9: (15.47492, 0.3436333, -0.668056, 0.610877, -0.3539887, 0.1222869, -0.02212438, 0.001558688, 0.0, 0.0),
    10: (-9.377219, -0.09400596, -0.2397102, 0.2851345, -0.1383891, 0.03643128, -0.005217288, 0.0003259606, 3.190262e-06, -1.026926e-06),
    11: (-3.95419, -0.1833529, 0.04631007, 0.03555782, -0.05258188, 0.03160545, -0.01041548, 0.001914639, -0.0001822258, 6.906664e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.1, None),  # 1
    (1.7426, 0.6712, 1.545),
    (35.3824, 0.2466, None),
    (-7.2012, 0.3836, 1.671),
    (-91.2745, 0.1967, None),  # 5
    (-2.4067, 0.5068, 1.545),
    (-0.9065, 0.04, None),
    (-51.3889, 0.3113, 1.671),
    (7.2981, 0.1506, None),
    (1.0273, 0.33, 1.545),  # 10
    (0.6285, 0.4, None),
    (INF, 0.21, 1.563),
    (INF, 0.412708, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11754813B2/example-2")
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
