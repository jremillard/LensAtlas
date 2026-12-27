"""US11016272B2/example-4: miniature camera lens, 9 elements, 6.15 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 6.15 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.328, 0.747, (1.5443, 55.9)),  # 1
    (16.63, 0.021, None),  # 2: stop
    (5.045, 0.291, (1.6707, 19.2)),
    (3.152, 0.527, None),
    (78.026, 0.564, (1.5443, 55.9)),  # 5
    (-40.709, 0.068, None),
    (26.693, 0.37, (1.5443, 55.9)),
    (64.944, 0.33, None),
    (18.893, 0.512, (1.5443, 55.9)),
    (-11.164, 0.26, None),  # 10
    (-2.964, 0.258, (1.6707, 19.2)),
    (-3.208, 0.042, None),
    (-5.877, 0.309, (1.5443, 55.9)),
    (-6.7, 0.031, None),
    (15.45, 0.297, (1.5443, 55.9)),  # 15
    (12.087, 0.548, None),
    (68.554, 0.8, (1.5443, 55.9)),
    (2.949, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.609, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.4905, -5.253e-03, -3.63e-03, 4.287e-04, 5.915e-05, -8.812e-04, 4.766e-04, -9.963e-05),
    2: (0.0, -4.533e-02, 5.034e-02, -3.097e-02, 8.548e-03, 2.118e-04, -7.034e-04, 1.042e-04),
    3: (-28.41, -2.107e-02, 3.156e-02, -1.235e-02, 1.76e-03, -4.894e-04, 7.575e-04, -2.218e-04),
    4: (-5.526, 1.59e-02, -1.504e-02, 4.273e-02, -4.672e-02, 3.175e-02, -1.261e-02, 2.503e-03),
    5: (0.0, -1.782e-02, -6.261e-03, -2.392e-03, 7.476e-03, -8.379e-03, 3.302e-03, 4.602e-05),
    6: (0.0, -5.258e-02, -2.2e-02, -5.07e-03, 1.13e-02, -2.974e-04, -2.39e-03, 7.175e-04),
    7: (0.0, -3.545e-02, -2.222e-02, 7.892e-03, 1.149e-03, 1.383e-03, 1.068e-04, -2.386e-04),
    8: (0.0, -3.541e-02, 1.04e-02, -3.968e-03, 6.473e-04, 6.503e-04, -4.314e-04, 1.537e-04),
    9: (0.0, -5.646e-02, 5.381e-03, -1.285e-02, 6.342e-03, -2.197e-03, 2.621e-04, 1.114e-05),
    10: (0.0, -2.251e-02, 3.392e-03, -1.29e-03, -2.286e-03, 1.271e-03, -1.958e-04, 1.42e-06),
    11: (0.03865, -2.312e-02, 1.522e-02, -1.157e-04, -7.537e-04, 1.988e-04, -5.157e-05, 2.139e-06),
    12: (-4.861, -4.235e-02, 1.738e-02, -5.08e-03, 2.137e-03, -4.522e-04, 6.774e-06, 4.109e-06),
    13: (0.0, 3.675e-03, 2.988e-03, -3.217e-03, 3.889e-04, -2.773e-05, 1.468e-05, -1.593e-06),
    14: (0.0, 1.141e-02, -5.033e-03, -5.806e-05, 1.693e-04, -6.763e-06, -7.718e-07, -8.299e-08),
    15: (0.0, -6.789e-03, -5.857e-03, 2.697e-04, 3.606e-04, -1.079e-04, 1.576e-05, -9.752e-07),
    16: (0.0, -1.465e-02, 1.471e-03, -6.524e-04, 1.032e-04, -7.362e-06, 6.296e-07, -3.978e-08),
    17: (0.0, -8.27e-02, 1.936e-02, -1.763e-03, 3.099e-05, 5.837e-06, -3.664e-07, 4.882e-09),
    18: (-8.125, -4.158e-02, 1.061e-02, -1.96e-03, 2.328e-04, -1.632e-05, 6.127e-07, -9.507e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016272B2/example-4")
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
