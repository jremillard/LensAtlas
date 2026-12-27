"""US10254514B1/embodiment-2: miniature camera lens, 7 elements, 3.81 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.04, None),  # 1: stop
    (1.5968, 0.2, (1.6713, 19.24)),
    (1.2769, 0.06, None),
    (2.0972, 0.438, (1.5445, 55.99)),
    (-20.3196, 0.03, None),  # 5
    (3.4251, 0.205, (1.6713, 19.24)),
    (2.9926, 0.49, None),
    (9.8873, 0.358, (1.9459, 17.98)),
    (6.6209, 0.318, None),
    (-3.0112, 0.782, (1.5352, 56.09)),  # 10
    (-0.9165, 0.02, None),
    (32.51, 0.205, (1.5352, 56.09)),
    (9.2006, 0.302, None),
    (4.1645, 0.497, (1.8042, 46.5)),
    (1.2594, 0.672, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.76, -1.2261e-01, 1.5011e-01, -2.19e-01, -3.6003e-02, 6.628e-02, 9.1623e-02, -6.923e-02),
    3: (-7.0769, 5.1727e-02, -1.0991e-01, 1.0953e-01, -3.0939e-01, 8.6793e-02, 2.0841e-01, -1.2159e-01),
    4: (-16.911, 3.756e-02, -3.1419e-02, 2.212e-01, -1.0082e-01, -1.0782e-01, 1.554e-01, -5.7774e-02),
    5: (-14.92, -6.8991e-02, 3.0151e-02, 3.8501e-02, 1.4014e-01, -3.4715e-02, 8.5706e-02, -1.3157e-01),
    6: (0.0, -3.5214e-02, -1.0757e-01, 3.3672e-02, 4.0507e-02, -1.4455e-02, -9.4254e-02, 5.4103e-02),
    7: (0.0, -2.8449e-02, -5.8394e-02, -7.2088e-02, 1.0048e-01, 1.5631e-02, -1.4154e-01, 9.4134e-02),
    8: (56.773, -1.3865e-01, -7.527e-03, -1.9578e-02, 2.6087e-02, 1.1731e-02, -3.0223e-02, 1.5275e-02),
    9: (-1.5249, -1.0221e-01, 1.4402e-03, 3.4135e-03, 1.3783e-03, 1.9688e-03, -1.4113e-03, 3.9274e-04),
    10: (1.3776, 1.629e-02, 2.165e-02, -1.0099e-02, -1.0295e-05, 1.6016e-03, 3.3244e-04, -3.0971e-04),
    11: (-2.664, -8.2815e-02, 3.2562e-02, -6.4745e-04, -3.471e-04, -5.7668e-05, -8.674e-06, 3.8105e-06),
    12: (90.629, -1.4226e-03, -2.0333e-04, -8.5166e-05, -1.7414e-04, 3.2586e-05, 7.2666e-06, -9.4057e-07),
    13: (17.537, -8.5126e-03, -4.3431e-04, -1.133e-04, -3.4614e-06, -1.1202e-08, -1.3504e-07, -8.6217e-08),
    14: (-16.464, -2.773e-02, 8.5025e-04, -1.4724e-04, -1.1569e-05, -1.7501e-06, -1.1535e-06, -4.4834e-07),
    15: (-6.8486, -2.9137e-02, 3.7272e-03, -4.7976e-04, 3.4206e-05, -3.2521e-06, -5.0804e-08, 2.2168e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10254514B1/embodiment-2")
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
