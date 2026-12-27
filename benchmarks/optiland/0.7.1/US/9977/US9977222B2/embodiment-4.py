"""US9977222B2/embodiment-4: miniature camera lens, 6 elements, 4.41 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.41 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.398, None),  # 1: stop
    (1.615, 0.703, (1.544, 55.9)),
    (14.727, 0.074, None),
    (7.546, 0.25, (1.639, 23.5)),
    (2.414, 0.271, None),  # 5
    (5.093, 0.501, (1.544, 55.9)),
    (121.295, 0.362, None),
    (-2.163, 0.32, (1.639, 23.5)),
    (-2.342, 0.135, None),
    (3.572, 0.428, (1.544, 55.9)),  # 10
    (2.415, 0.249, None),
    (2.473, 0.74, (1.535, 55.7)),
    (1.862, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.249, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.067354, 3.9372e-03, -2.1478e-02, 1.0034e-01, -1.9244e-01, 1.7135e-01, -6.0594e-02, 0.0),
    3: (-88.418, -1.6653e-01, 4.5652e-01, -7.3029e-01, 7.451e-01, -4.641e-01, 1.1821e-01, 0.0),
    4: (-61.855, -3.0857e-01, 8.5635e-01, -1.3785e+00, 1.4516e+00, -9.1552e-01, 2.4775e-01, 0.0),
    5: (-25.191, -2.2753e-02, 2.6271e-01, -5.0872e-01, 6.997e-01, -5.5546e-01, 1.9143e-01, 0.0),
    6: (-74.64, -3.9949e-02, -4.4246e-02, -1.6791e-02, 1.2727e-01, -1.9226e-01, 9.5371e-02, 0.0),
    7: (9.198, -3.3727e-02, -9.0607e-02, 2.6788e-01, -6.1762e-01, 7.7399e-01, -5.0518e-01, 1.3532e-01),
    8: (-0.81106, 7.4034e-02, -1.1351e-01, 8.8873e-02, -1.3483e-02, -2.1893e-02, 4.145e-03, 0.0),
    9: (-11.781, -2.5869e-02, -1.1653e-01, 1.5834e-01, -6.7795e-02, 7.2212e-03, 8.5537e-04, 0.0),
    10: (-54.716, 8.5552e-02, -2.4202e-01, 1.7106e-01, -6.841e-02, 9.2972e-03, 5.1002e-04, 0.0),
    11: (-35.016, 2.1713e-02, -7.5796e-02, 4.5618e-02, -1.6163e-02, 3.0602e-03, -2.2932e-04, 0.0),
    12: (-1.7726, -3.1939e-01, 1.7658e-01, -5.4513e-02, 1.0355e-02, -1.1941e-03, 7.6834e-05, -2.1202e-06),
    13: (-0.79257, -2.1291e-01, 9.089e-02, -3.0083e-02, 6.723e-03, -9.2615e-04, 6.9551e-05, -2.1528e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977222B2/embodiment-4")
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
