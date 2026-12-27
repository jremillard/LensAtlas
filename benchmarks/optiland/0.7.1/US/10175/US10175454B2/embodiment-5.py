"""US10175454B2/embodiment-5: miniature camera lens, 6 elements, 2.1 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.1 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.287, 2.664, (1.804, 46.6)),  # 1
    (4.486, 4.666, None),
    (-6.29, 2.865, (1.614, 26)),
    (-4.236, 1.26, None),
    (13.322, 2.299, (1.544, 56)),  # 5
    (-2.763, -0.136, None),
    (INF, 0.395, None),  # 7: stop
    (12.838, 0.45, (1.661, 20.3)),
    (2.206, 0.146, None),
    (3.447, 1.644, (1.544, 56)),  # 10
    (-2.507, 0.891, None),
    (-66.398, 0.608, (1.642, 22.5)),
    (2.473, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.447, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-8.3343, -7.8971e-04, -8.8188e-07, -4.8733e-06, 3.6395e-07, -6.2734e-09, 0.0, 0.0),
    4: (-7.2168, 9.8146e-05, -1.6008e-04, 1.4945e-05, -7.25e-07, 1.8993e-08, 0.0, 0.0),
    5: (-8.6422, 1.1312e-02, -5.7397e-03, 1.451e-03, -2.6676e-04, 1.6731e-05, 0.0, 0.0),
    6: (-19.731, -3.6872e-02, 2.6618e-02, -1.9495e-02, 8.1813e-03, -1.5434e-03, 7.2421e-05, 0.0),
    8: (49.843, 7.0407e-03, -4.4012e-02, 1.9285e-02, 8.5727e-04, -3.4111e-03, 0.0, 0.0),
    9: (-2.9116, -5.58e-02, 3.3265e-02, -2.9886e-02, 2.0911e-02, -7.9973e-03, 1.0954e-03, 0.0),
    10: (1.3818, -4.8967e-02, 3.9019e-02, -3.8565e-02, 2.742e-02, -1.0651e-02, 2.0642e-03, -1.5763e-04),
    11: (-4.7441, -5.3139e-02, 2.884e-02, -2.5792e-02, 1.984e-02, -9.2519e-03, 2.3107e-03, -2.2171e-04),
    12: (-99.0, -1.7123e-01, 6.205e-02, -2.0536e-02, 6.071e-03, -1.5556e-03, 2.8104e-04, -2.1169e-05),
    13: (-12.321, -7.7343e-02, 2.9154e-02, -8.677e-03, 1.7516e-03, -2.2666e-04, 1.7037e-05, -5.5522e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175454B2/embodiment-5")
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
