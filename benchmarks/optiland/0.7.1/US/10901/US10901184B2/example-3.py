"""Miniature camera lens, 6 elements, 5.2 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.778146, 0.034307, -0.004493, 0.105082, -0.365244, 0.724763, -0.803614, 0.470809, -0.114982, 0.0),
    2: (0.231531, -0.005289, -0.044471, 0.306088, -0.905257, 1.604151, -1.620327, 0.848014, -0.184693, 0.0),
    3: (0.1, 0.025, 0.025, 0.024755, 0.025, 0.001886, -0.025, -0.025, 0.015458, 0.0),
    4: (0.1, 0.014955, 0.045, 0.045, 0.045, 0.045, 0.03508, -0.00957, -0.069984, 0.0),
    5: (1.056224, -0.194002, 0.006183, 0.330325, -0.816773, 2.017686, -2.874559, 2.13212, -0.709461, 0.0),
    6: (-0.807369, -0.156432, 0.021831, 0.364204, -0.545066, 0.412711, 0.366643, -0.950634, 0.46364, 0.0),
    7: (-0.3275, -0.105461, -0.077993, 0.230192, -0.335702, 0.650596, -0.728282, 0.376863, -0.073753, 0.0),
    8: (0.868247, -0.103005, -0.105168, 0.296703, -0.512904, 0.782773, -0.677921, 0.285563, -0.046291, 0.0),
    9: (-7.862036, -0.016801, -0.269163, 0.312986, -0.235249, 0.289946, -0.268626, 0.10964, -0.015173, 0.0),
    10: (-7.226317, 0.047921, -0.120835, 0.019549, 0.175814, -0.197408, 0.092301, -0.020451, 0.001764, 0.0),
    11: (16.029987, -0.191682, 0.120853, -0.063008, 0.033712, -0.014344, 0.003895, -0.000575, 3.5e-05, 0.0),
    12: (0.059056, -0.285858, 0.218788, -0.16768, 0.099816, -0.043004, 0.012674, -0.002409, 0.000265, -1.3e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4336, 0.6856, 1.546),  # 1
    (11.2062, 0.1269, None),
    (-33.4236, 0.2325, 1.667),
    (5.3309, 0.2153, None),
    (4.8308, 0.2377, 1.644),  # 5
    (3.0348, 0.4445, None),
    (10.3957, 0.3725, 1.644),
    (-28.6398, 0.4995, None),
    (-2.7135, 0.35, 1.546),
    (-2.5699, 0.4115, None),  # 10
    (14.3889, 0.4, 1.536),
    (2.2773, 0.63, None),
    (INF, 0.21, 1.518),
    (INF, 0.2908, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10901184B2/example-3")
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
