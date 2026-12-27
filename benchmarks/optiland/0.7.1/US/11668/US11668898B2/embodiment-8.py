"""US11668898B2/embodiment-8: wide-angle lens, 5 elements, 2.75 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 2.75 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.272, None),  # 1
    (INF, 0.012, None),  # 2: stop
    (2.36, 0.453, (1.545, 56.1)),
    (94.801, -0.032, None),
    (INF, 0.236, None),  # 5
    (-17.005, 0.607, (1.545, 56.1)),
    (-1.918, -0.361, None),
    (INF, 0.623, None),
    (-0.613, 0.23, (1.669, 19.5)),
    (-1.165, 0.03, None),  # 10
    (1.955, 0.58, (1.566, 37.4)),
    (-4.637, 0.194, None),
    (1.189, 0.415, (1.534, 55.9)),
    (0.76, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.232, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-1.1951, -7.6165e-02, -4.4534e-02, -1.574e-01, -1.395e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (90.0, -2.1772e-01, -2.3898e-01, 4.3545e-02, -3.0046e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-90.0, -2.6718e-01, 2.4791e-02, -1.1928e+00, 1.8074e+00, 2.5273e-01, -1.6575e+00, 0.0, 0.0, 0.0),
    7: (0.15252, -1.1097e-01, -3.1424e-01, 1.6404e-01, 1.3474e-01, 9.1245e-01, -1.9968e+00, 9.5976e-01, 0.0, 0.0),
    9: (-0.93741, 7.2753e-01, -1.6979e+00, 1.2034e+00, 4.09e+00, -8.4489e+00, 4.3882e+00, 1.1497e+00, -1.1345e+00, 0.0),
    10: (-0.99042, 3.1039e-01, -1.2827e+00, 2.4634e+00, -2.492e+00, 1.7835e+00, -1.2499e+00, 6.9664e-01, -1.6664e-01, 0.0),
    11: (-0.25083, -2.0149e-03, -3.3811e-01, 6.903e-01, -9.9119e-01, 9.2158e-01, -5.3978e-01, 1.9068e-01, -3.7041e-02, 3.04e-03),
    12: (-57.504, 3.4441e-01, -3.2602e-01, 7.5301e-02, 5.5572e-02, -5.1663e-02, 1.8919e-02, -3.5532e-03, 3.1941e-04, -9.7787e-06),
    13: (-1.0258, -3.3919e-01, -1.1789e-01, 4.747e-01, -5.2828e-01, 3.0706e-01, -1.0132e-01, 1.9165e-02, -1.9427e-03, 8.2023e-05),
    14: (-2.0127, -3.7149e-01, 3.2803e-01, -2.0946e-01, 9.1233e-02, -2.6841e-02, 5.2428e-03, -6.502e-04, 4.616e-05, -1.4205e-06),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 9, 4: 11, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-8")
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
