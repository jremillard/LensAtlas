"""US10310223B2/embodiment-3: miniature camera lens, 6 elements, 8.63 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.63 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.64, None),  # 1: stop
    (3.473, 2.3, (1.544, 55.9)),
    (-19.872, 0.37, None),
    (-6.91, 0.666, (1.544, 55.9)),
    (-3.777, 0.1, None),  # 5
    (17.185, 1.061, (1.66, 20.4)),
    (2.085, 0.593, None),
    (24.93, 2.267, (1.639, 23.3)),
    (-9.492, 0.049, None),
    (17.721, 0.859, (1.544, 55.9)),  # 10
    (10.729, 0.271, None),
    (8.938, 0.667, (1.515, 56.5)),
    (5.11, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.342, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15589, -6.5866e-04, -1.1264e-04, -1.8601e-05, -4.0845e-06, -2.1278e-07, 0.0, 0.0),
    3: (76.817, -4.3804e-03, 3.0152e-03, -1.3542e-03, 3.2575e-04, -2.6868e-05, 0.0, 0.0),
    4: (-51.277, -1.3921e-02, 1.7833e-02, -8.8032e-03, 2.5532e-03, -3.3934e-04, 1.7425e-05, 0.0),
    5: (-18.012, 1.8068e-02, -7.4542e-03, 2.6306e-03, -1.0731e-03, 3.5687e-04, -4.0065e-05, 0.0),
    6: (-90.0, 1.3584e-02, -2.3595e-02, 9.8476e-03, -3.3212e-03, 7.3769e-04, -7.4035e-05, 0.0),
    7: (-1.0105, -2.5471e-02, 9.2955e-03, -3.6478e-03, 9.1094e-04, -8.5147e-05, 0.0, 0.0),
    8: (83.53, 3.5914e-03, 2.4154e-03, -4.2762e-04, -2.3328e-05, 1.3365e-05, 0.0, 0.0),
    9: (-90.0, -4.3782e-02, 3.3141e-02, -1.6125e-02, 4.6329e-03, -7.8948e-04, 7.3402e-05, -2.7923e-06),
    10: (-7.7236, -3.9535e-02, 2.6957e-02, -1.1274e-02, 2.2209e-03, -2.3898e-04, 1.3363e-05, -1.9029e-07),
    11: (-57.951, -2.5758e-02, 1.5356e-02, -2.433e-03, -2.8785e-04, 1.3967e-04, -1.6873e-05, 6.9976e-07),
    12: (-46.351, -6.7973e-02, 3.131e-02, -7.0514e-03, 9.347e-04, -7.1881e-05, 2.9242e-06, -4.7716e-08),
    13: (-5.8199, -4.9176e-02, 1.507e-02, -3.3436e-03, 4.1065e-04, -3.0047e-05, 2.1401e-06, -1.0067e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-3")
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
