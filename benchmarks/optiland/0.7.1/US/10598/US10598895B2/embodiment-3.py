"""US10598895B2/embodiment-3: miniature camera lens, 7 elements, 3.775 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.775 / 2.2
HALF_FIELD = 38.445

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.04, None),  # 1: stop
    (38.1419, 0.2, (1.6713, 19.24)),
    (15.1871, 0.134, None),
    (2.5908, 0.583, (1.5445, 55.99)),
    (-8.0072, 0.03, None),  # 5
    (2.6923, 0.205, (1.6713, 19.24)),
    (2.1049, 0.528, None),
    (9.5659, 0.43, (1.7174, 29.5)),
    (3.9168, 0.235, None),
    (-9.791, 1.125, (1.5388, 56.07)),  # 10
    (-0.7502, 0.02, None),
    (21.9492, 0.2, (1.9108, 35.25)),
    (3.7315, 0.359, None),
    (3.3295, 0.2, (1.5388, 56.07)),
    (0.7925, 0.554, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.1253e-02, 7.7855e-02, -4.7093e-02, 1.4643e-02, -6.3589e-02, 1.1726e-01, -6.2022e-02),
    3: (-98.944, -1.0215e-01, 1.5491e-01, -2.8679e-02, -1.7908e-01, 1.5021e-01, 6.8117e-02, -9.3395e-02),
    4: (-14.593, 1.65e-02, 7.9314e-03, 1.2959e-02, -7.1078e-02, -8.0253e-02, 2.2772e-01, -1.4719e-01),
    5: (-19.162, -7.2519e-02, -4.6469e-02, 1.3217e-01, -1.7635e-01, 1.1839e-02, 1.093e-01, -6.4342e-02),
    6: (0.0, -6.6379e-02, -4.9243e-02, 9.575e-02, -7.8488e-02, -2.4114e-02, 6.5963e-02, -2.3383e-02),
    7: (0.0, -6.3268e-02, -4.614e-02, 5.1146e-02, -2.1205e-02, -3.6638e-02, 4.109e-02, -1.0725e-02),
    8: (-96.314, -1.1831e-01, -5.2826e-03, -1.6035e-02, 2.7108e-02, 1.5875e-02, -2.8566e-02, 9.6492e-03),
    9: (5.5397, -1.0275e-01, 4.0931e-03, 3.3646e-03, 8.0271e-04, 1.7293e-03, -1.0312e-03, 7.1692e-05),
    10: (31.569, -9.8972e-04, 2.181e-02, -8.9232e-03, -6.2937e-05, 9.7557e-04, 4.5617e-05, -1.3446e-04),
    11: (-3.3377, -7.9303e-02, 3.1816e-02, -8.0968e-04, -4.6435e-04, -1.2561e-04, -3.5168e-05, 1.3112e-06),
    12: (84.096, -1.7858e-02, -2.6762e-05, -2.8319e-04, -2.9196e-04, 1.4064e-05, 9.166e-06, 9.5049e-07),
    13: (-55.273, -1.3455e-02, -2.088e-03, -1.5508e-04, 2.2644e-05, 6.3126e-06, 1.2424e-06, 2.2424e-07),
    14: (-24.401, -4.3946e-02, 2.578e-03, 3.3133e-04, 2.3123e-05, 6.0922e-07, -1.3463e-07, -7.7852e-08),
    15: (-5.1088, -3.8678e-02, 5.7887e-03, -4.1195e-04, -8.8782e-06, 5.6263e-07, 2.4421e-07, -7.8938e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10598895B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
