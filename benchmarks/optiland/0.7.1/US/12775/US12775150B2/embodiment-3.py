"""US12775150B2/embodiment-3: wide-angle lens, 6 elements, 1.82 mm, f/2.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.82 / 2.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (-67.6929, 0.55, (1.534, 56)),  # 1
    (2.7275, 1.333, None),
    (-2.4192, 1.109, (1.545, 54.8)),
    (-1.2152, 0.066, None),
    (1.4819, 0.383, (1.615, 25.3)),  # 5
    (0.9738, 0.188, None),
    (INF, -0.096, None),  # 7: stop
    (1.6177, 0.672, (1.544, 56)),
    (-2.4749, 0.173, None),
    (-2.5328, 0.28, (1.697, 16.3)),  # 10
    (-6.8356, 0.232, None),
    (INF, 0.419, None),
    (3.4585, 0.449, (1.669, 19.5)),
    (2.126, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.194, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-61.9731, -5.0318e-03, 4.64693e-03, -1.16826e-03, 1.51525e-04, -1.00181e-05, 2.67984e-07, 0.0, 0.0, 0.0),
    2: (0.242291, -1.07047e-02, 7.95486e-03, -1.1641e-03, 1.56653e-03, -9.73848e-04, 1.85507e-04, 0.0, 0.0, 0.0),
    3: (-1.62677, -6.23486e-02, 6.03151e-02, -3.74726e-02, 1.55968e-02, -3.61806e-03, 3.51701e-04, 0.0, 0.0, 0.0),
    4: (-6.3801, -4.11389e-02, 1.79345e-02, -7.66784e-03, 6.58316e-03, -3.49196e-03, 7.29302e-04, 0.0, 0.0, 0.0),
    5: (-5.05694, 1.34247e-01, 1.95783e-01, -1.26892e+00, 2.32799e+00, -2.74075e+00, 1.3215e+00, 0.0, 0.0, 0.0),
    6: (-0.581214, -7.04715e-01, 1.25729e+00, 9.30282e+00, -1.05557e+02, 4.78999e+02, -1.19385e+03, 1.57556e+03, -8.54544e+02, 0.0),
    8: (1.16084, -1.76467e-01, 8.78437e-01, -1.18375e+00, -2.01921e+00, 8.56193e+00, -8.19633e+00, 0.0, 0.0, 0.0),
    9: (-12.0745, -2.66644e-01, 4.45578e-01, -5.92583e-01, 4.82621e-01, -6.10499e-01, 2.11163e+00, 0.0, 0.0, 0.0),
    10: (-36.2201, -6.78731e-01, 1.51346e+00, -3.42002e+00, 4.26299e+00, -2.61435e+00, -3.83607e+00, 6.44383e+00, 0.0, 0.0),
    11: (-90.0, -1.99347e-01, 5.76325e-01, -3.35168e-01, -9.91543e-01, 2.55983e+00, -2.40277e+00, 8.34708e-01, 0.0, 0.0),
    13: (-26.9083, -2.39794e-01, 7.78653e-02, 1.82906e-01, -5.28388e-01, 7.69476e-01, -6.75135e-01, 3.5012e-01, -9.78306e-02, 1.12924e-02),
    14: (0.132334, -3.10448e-01, 1.58808e-01, -1.64363e-02, -9.57505e-02, 1.11855e-01, -6.34515e-02, 1.99605e-02, -3.29594e-03, 2.21162e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-3")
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
