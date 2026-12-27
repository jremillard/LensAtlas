"""US10895716B2/embodiment-11: miniature camera lens, 6 elements, 6.2 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.2 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (1.705, 0.976, (1.536, 56.1)),
    (69.85, 0.067, None),
    (7.662, 0.199, (1.657, 18.7)),
    (2.716, 0.426, None),  # 5
    (5.277, 0.456, (1.567, 28.2)),
    (7.346, 0.181, None),
    (INF, 0.504, None),
    (-5.692, 0.305, (1.657, 18.7)),
    (-4.508, 0.035, None),  # 10
    (-4.428, 0.25, (1.617, 23.5)),
    (-49.523, 1.048, None),
    (-4.75, 0.452, (1.657, 18.7)),
    (-84.672, 0.28, None),
    (INF, 0.21, (1.508, 64.2)),  # 15
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.29064, 2.4223e-03, 7.7095e-04, -7.1667e-03, 5.7753e-03, -3.0754e-03, 5.3494e-04, 0.0, 0.0, 0.0),
    3: (-15.198, -1.2976e-01, 1.9738e-01, -1.3787e-01, 4.5958e-02, -5.6737e-03, -1.2469e-04, 0.0, 0.0, 0.0),
    4: (-85.032, -1.6847e-01, 3.5648e-01, -2.2882e-01, 5.1383e-02, 7.5626e-03, -4.0755e-03, 0.0, 0.0, 0.0),
    5: (-7.3752, -3.2403e-02, 2.6074e-01, -1.4769e-01, 8.8233e-02, -2.9434e-02, -4.2214e-03, 0.0, 0.0, 0.0),
    6: (16.297, -3.229e-02, 6.6955e-02, 2.0205e-02, -3.3221e-03, -1.3802e-02, 7.4519e-03, 0.0, 0.0, 0.0),
    7: (23.149, -6.369e-02, 1.2329e-02, 5.8675e-02, -8.8325e-02, 5.3348e-02, -1.0754e-02, 0.0, 0.0, 0.0),
    9: (24.263, -2.0421e-01, 1.0219e-01, -1.3066e+00, 4.0796e+00, -6.507e+00, 4.9724e+00, -1.4178e+00, 0.0, 0.0),
    10: (11.588, -3.1105e-01, 1.5802e-01, 5.1777e-01, -1.4344e+00, 1.2994e+00, -4.6794e-01, 5.7558e-02, 0.0, 0.0),
    11: (-1.1751, -3.2356e-01, 4.8745e-01, 3.1277e-01, -1.9154e+00, 2.0016e+00, -3.2902e-01, -7.355e-01, 5.0465e-01, -1.0261e-01),
    12: (1.4401, -1.0792e-01, 3.0938e-01, -4.9627e-01, 4.3559e-01, -2.2867e-01, 7.3435e-02, -1.3602e-02, 1.1087e-03, 0.0),
    13: (-90.0, -2.2274e-01, 3.0177e-01, -3.1346e-01, 2.2874e-01, -1.135e-01, 3.7008e-02, -7.5069e-03, 8.5536e-04, -4.1801e-05),
    14: (12.203, -1.5396e-01, 1.6342e-01, -1.3737e-01, 7.8474e-02, -3.0567e-02, 7.9864e-03, -1.3476e-03, 1.3382e-04, -5.9429e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-11")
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
