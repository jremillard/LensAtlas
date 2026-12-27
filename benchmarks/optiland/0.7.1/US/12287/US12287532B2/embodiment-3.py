"""US12287532B2/embodiment-3: wide-angle lens, 6 elements, 2.64 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 2
EPD = 2.64 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.108, None),  # 1
    (INF, 0.075, None),  # 2: stop
    (-11.3025, 0.255, (1.545, 56.1)),
    (-8.7806, 0.038, None),
    (INF, 0.096, None),  # 5
    (12.4059, 0.549, (1.544, 56)),
    (-1.2924, -0.2, None),
    (INF, 0.23, None),
    (-2.4524, 0.264, (1.669, 19.5)),
    (-16.7742, 0.405, None),  # 10
    (-1.8735, 0.853, (1.544, 56)),
    (-0.9987, 0.03, None),
    (12.4682, 0.318, (1.686, 18.4)),
    (3.2084, 0.032, None),
    (0.6879, 0.3, (1.566, 37.4)),  # 15
    (0.5444, 0.9, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.428, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    3: (0.0, -1.90453699e-01, 5.27068013e-03, -7.29127397e-02, -5.11672119e-01, 1.89031887e+00, -2.13689409e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, -3.61820482e-01, 3.10347246e-02, -6.15789419e-02, 6.26100716e-01, -9.00273835e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.93356367e-01, -2.54799002e-01, 2.04942487e-01, 2.67192763e-02, -1.26708955e+00, 3.92537107e+00, -5.09181512e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.83782, -7.85754881e-02, -9.6450402e-01, 2.81807711e+00, -4.78852684e+00, 4.36958132e+00, -1.83668758e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-26.829, -2.26677881e-01, -1.33056705e-01, 1.595872e+00, -3.82716695e+00, 4.93749e+00, -4.01474311e+00, 1.90676773e+00, -3.81276849e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.93089924e-01, 2.90887132e-01, -1.61523565e-01, -8.04774915e-02, 1.37299609e-01, -6.30771707e-02, 9.71535425e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.00202, -1.89581698e-01, 2.28218966e-01, -7.3426041e-02, 1.47070278e-02, -9.81998403e-03, 3.73211291e-03, -4.39166846e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-1.99888, -9.12043864e-02, 9.25386627e-02, -2.13018422e-01, 2.80118123e-01, -2.06524661e-01, 8.56616963e-02, -1.80956267e-02, 1.49466772e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 3.46846946e-01, -4.41844792e-01, 2.5037492e-01, 1.65453964e-01, -6.03714612e-01, 7.74652773e-01, -6.17618675e-01, 3.3529618e-01, -1.26962869e-01, 3.34614432e-02, -6.00155156e-03, 6.96762902e-04, -4.71132767e-05, 1.40633599e-06),
    14: (-6.65054, 3.04074127e-01, -3.99753808e-01, 2.91335499e-01, -1.45993465e-01, 5.00285999e-02, -1.15141066e-02, 1.72978498e-03, -1.60489649e-04, 8.21109562e-06, -1.7359799e-07, 0.0, 0.0, 0.0, 0.0),
    15: (-2.406, -1.38422594e-01, 4.14791824e-02, -6.9794019e-03, -1.42681158e-02, 1.30302278e-02, -4.85302023e-03, 9.71267217e-04, -1.09718348e-04, 6.6061099e-06, -1.65125651e-07, 0.0, 0.0, 0.0, 0.0),
    16: (-2.23713, -1.7250375e-01, 1.19494473e-01, -7.96567781e-02, 3.80390745e-02, -1.18205569e-02, 2.3769376e-03, -3.06571816e-04, 2.43727646e-05, -1.08167396e-06, 2.04060165e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 9, 4: 11, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287532B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
