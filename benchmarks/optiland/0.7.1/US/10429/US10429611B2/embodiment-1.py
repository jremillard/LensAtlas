"""US10429611B2/embodiment-1: miniature camera lens, 7 elements, 4.02 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.02 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.666, 0.361, (1.544, 56)),  # 1
    (4.176, 0.117, None),
    (INF, -0.067, None),  # 3: stop
    (2.487, 0.2, (1.688, 18.7)),
    (1.983, 0.19, None),  # 5
    (3.819, 0.663, (1.544, 56)),
    (-4.653, 0.45, None),
    (-2.307, 0.2, (1.64, 21.8)),
    (-3.839, 0.06, None),
    (2.819, 0.336, (1.586, 27.9)),  # 10
    (4.48, 0.511, None),
    (35.18, 0.656, (1.609, 27.8)),
    (17.48, 0.114, None),
    (2.469, 0.939, (1.576, 36.4)),
    (1.576, 0.45, None),  # 15
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.7927, 1.7765e-03, -4.0872e-02, 1.0971e-01, -3.2922e-01, 5.6455e-01, -5.7753e-01, 3.5035e-01, -1.1528e-01, 1.5854e-02),
    2: (-3.2067, 4.405e-03, -1.0793e-01, 2.9057e-01, -1.0504e+00, 2.4342e+00, -3.3352e+00, 2.7023e+00, -1.1979e+00, 2.2477e-01),
    4: (-13.537, 5.3101e-02, -1.5893e-01, 2.7039e-01, -2.0868e-01, -4.5672e-01, 1.4442e+00, -1.6441e+00, 8.9304e-01, -1.9261e-01),
    5: (-5.4665, -1.2328e-03, -6.2908e-02, 4.0266e-01, -1.2502e+00, 2.3289e+00, -2.7585e+00, 2.0205e+00, -8.2814e-01, 1.4511e-01),
    6: (-67.992, 9.3322e-02, -1.7794e-01, -7.8109e-02, 1.222e+00, -3.1866e+00, 4.3622e+00, -3.4298e+00, 1.459e+00, -2.5857e-01),
    7: (-82.489, -1.7129e-01, 1.4409e-01, -1.9185e-01, 1.7558e-01, -1.0557e-01, 4.6672e-02, -2.0515e-02, 5.4913e-03, 3.2048e-04),
    8: (0.23891, -1.4902e-01, 2.4554e-01, -4.3316e-01, 7.2257e-01, -7.9584e-01, 5.4599e-01, -2.317e-01, 5.7121e-02, -6.2677e-03),
    9: (-17.125, -2.1283e-01, 1.8212e-01, -1.5039e-02, -1.9947e-01, 3.274e-01, -2.8708e-01, 1.4585e-01, -4.0221e-02, 4.702e-03),
    10: (0.24106, -1.7629e-02, -8.8915e-02, 1.623e-01, -1.7277e-01, 1.1821e-01, -5.7427e-02, 1.964e-02, -4.2562e-03, 4.2589e-04),
    11: (-4.4726, 1.3176e-01, -2.5212e-01, 2.7556e-01, -1.9158e-01, 8.4473e-02, -2.3429e-02, 3.9096e-03, -3.4826e-04, 1.1677e-05),
    12: (0.0, 1.2371e-01, -1.5706e-01, 1.0813e-01, -5.5111e-02, 1.776e-02, -2.3123e-03, -5.3751e-04, 2.499e-04, -2.7846e-05),
    13: (0.0, 1.0632e-01, -9.5019e-02, 4.851e-02, -1.8348e-02, 5.1756e-03, -1.0421e-03, 1.3722e-04, -1.0322e-05, 3.3193e-07),
    14: (-3.7386, -9.6019e-02, 3.7019e-02, -1.9099e-02, 1.0131e-02, -3.5133e-03, 7.2875e-04, -8.8284e-05, 5.797e-06, -1.6019e-07),
    15: (-0.98883, -1.5365e-01, 6.8362e-02, -2.6138e-02, 7.2586e-03, -1.3794e-03, 1.7194e-04, -1.3312e-05, 5.7741e-07, -1.0695e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10429611B2/embodiment-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
