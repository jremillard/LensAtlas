"""US10247920B1/embodiment-2: miniature camera lens, 7 elements, 3.805 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.805 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.04, None),  # 1: stop
    (42.245, 0.419, (1.6713, 19.24)),
    (15.8463, 0.2, None),
    (1.9712, 0.634, (1.5445, 55.99)),
    (-7.6028, 0.03, None),  # 5
    (6.0706, 0.212, (1.6713, 19.24)),
    (3.8513, 0.733, None),
    (24.6926, 0.314, (1.6713, 19.24)),
    (3.6111, 0.114, None),
    (-6.8278, 0.535, (1.9108, 35.25)),  # 10
    (-1.679, 0.02, None),
    (-3.899, 0.612, (1.5388, 56.07)),
    (24.4689, 0.059, None),
    (3.9233, 0.557, (1.8042, 46.5)),
    (1.6898, 0.374, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (9.2895, -5.233e-02, 3.7518e-03, 7.2597e-02, -2.0743e-01, 2.9553e-01, -2.1316e-01, 6.1417e-02),
    3: (4.1071, -9.7324e-02, 1.0268e-01, -2.0568e-01, 4.459e-01, -6.1289e-01, 4.4599e-01, -1.3322e-01),
    4: (-7.6925, 6.5938e-02, -3.866e-02, -2.6823e-02, 6.6197e-02, -2.9706e-02, -4.0652e-02, 1.6576e-02),
    5: (1.7243, -4.0972e-02, -2.0464e-01, 5.4481e-01, -4.6156e-01, 1.4939e-01, -1.2368e-01, 7.9993e-02),
    6: (0.0, -7.9274e-02, -2.3986e-01, 6.1661e-01, -4.1894e-01, 1.7227e-01, -2.94e-01, 1.8641e-01),
    7: (0.0, -6.2564e-02, -1.0002e-01, 1.3456e-01, 3.2646e-02, -3.2617e-02, -1.5428e-01, 1.0691e-01),
    8: (-99.706, -1.2169e-01, -2.6169e-02, -3.7847e-02, 2.8062e-02, 2.3526e-02, -3.7889e-02, 6.5361e-03),
    9: (5.5388, -1.2351e-01, 6.4017e-03, 1.3171e-03, -3.2214e-04, 1.6014e-03, -1.1015e-03, 4.4365e-06),
    10: (3.6305, 1.283e-02, 2.2223e-02, -9.2595e-03, -3.5191e-04, 8.4341e-04, -2.3511e-05, -1.1051e-04),
    11: (-7.0196, -5.4377e-02, 3.1165e-02, -8.744e-04, -4.7639e-04, -1.0526e-04, -2.3165e-05, 7.0296e-06),
    12: (-90.574, -6.5041e-02, 1.6255e-03, 9.1371e-04, 1.835e-04, 1.8262e-04, 5.9045e-05, 1.4459e-05),
    13: (92.271, -6.3255e-04, -2.2436e-04, -6.2185e-05, 1.4929e-06, 6.6855e-07, -1.5287e-08, -6.9795e-09),
    14: (-99.582, -2.4566e-03, -4.5902e-04, 5.6935e-05, 1.0683e-05, 2.4387e-07, -1.0957e-07, -2.6532e-09),
    15: (-14.102, -2.1402e-02, 2.586e-03, -2.5214e-04, -1.1614e-06, 1.0908e-06, 2.0835e-07, -1.7781e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247920B1/embodiment-2")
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
