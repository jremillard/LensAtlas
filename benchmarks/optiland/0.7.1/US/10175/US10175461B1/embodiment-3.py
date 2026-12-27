"""US10175461B1/embodiment-3: wide-angle lens, 6 elements, 1.912 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.912 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (0.877, 0.272, (1.544, 56)),
    (0.517, 0.668, None),
    (-11.987, 0.244, (1.65, 21.4)),
    (-11.208, 0.035, None),  # 5
    (INF, 0.002, None),  # 6: stop
    (2.139, 0.64, (1.544, 56)),
    (-1.158, 0.026, None),
    (3.456, 0.235, (1.634, 23.9)),
    (1.312, 0.152, None),  # 10
    (4.877, 0.929, (1.544, 56)),
    (-1.292, 0.441, None),
    (-23.817, 0.368, (1.634, 23.9)),
    (1.373, 0.251, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.257, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.5821, -4.9534e-02, -3.6307e-02, 4.212e-03, 1.714e-03, 5.58e-04, 9.92e-04),
    3: (-0.89762, -3.395e-02, 1.7464e-01, 5.4768e-01, -6.8276e-01, -2.0195e-01, 7.8738e-01),
    4: (315.61, -5.7361e-02, -1.8207e-01, 5.2552e-01, -1.4485e-01, 1.6793e-01, 4.6997e-01),
    5: (395.38, -1.169e-01, -1.4259e-01, 1.9392e+00, -3.2098e-01, -1.45e+01, 4.2726e+01),
    7: (-3.0513, -8.8785e-02, -4.4975e-02, 1.3814e-02, -4.7825e-01, -5.1366e-01, 1.2106e+00),
    8: (-1.5858, -9.725e-02, -5.289e-01, 1.65e-01, 3.3783e-01, -4.5128e-02, -1.3203e+00),
    9: (10.409, -4.4939e-01, -2.4826e-02, -4.2928e-02, -7.0733e-02, 2.0579e-01, 1.2899e-01),
    10: (-6.5737, -1.3627e-01, 1.2875e-01, -5.3011e-02, 3.0473e-02, -1.3853e-02, 3.94e-04),
    11: (0.32539, -6.148e-03, -1.1717e-02, 2.6033e-02, -6.063e-03, -3.862e-03, 0.0),
    12: (-0.87525, 8.5663e-02, -8.7979e-02, 6.486e-03, 6.241e-03, 7.978e-03, 0.0),
    13: (360.82, -2.7309e-01, 4.2085e-02, -6.6069e-02, 2.0121e-02, 3.122e-03, 0.0),
    14: (-9.3767, -9.5048e-02, 1.4529e-02, -3.661e-03, 2.16e-04, 6.2e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175461B1/embodiment-3")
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
