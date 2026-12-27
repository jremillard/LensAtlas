"""US10317646B2/embodiment-8: wide-angle lens, 6 elements, 1.74 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.74 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-200.0, 0.263, (1.545, 56.1)),  # 1
    (1.052, 0.468, None),
    (INF, -0.105, None),
    (0.99, 0.327, (1.584, 28.2)),
    (1.419, 0.248, None),  # 5
    (INF, -0.008, None),  # 6: stop
    (4.522, 0.47, (1.545, 56.1)),
    (-1.64, 0.154, None),
    (5.111, 0.592, (1.545, 56.1)),
    (-1.084, 0.107, None),  # 10
    (-0.523, 0.271, (1.66, 20.4)),
    (-1.007, 0.269, None),
    (1.264, 0.824, (1.544, 56)),
    (1.331, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.29, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-45.0, 1.2786e-01, -6.9746e-02, 5.6253e-02, -3.0947e-02, 1.0877e-02, -1.75e-03, 0.0),
    2: (0.085974, -7.6534e-02, -3.7181e-01, 2.1214e+00, -5.355e+00, 7.205e+00, -3.9e+00, 0.0),
    4: (-1.2632, -1.5712e-01, -2.456e-01, 5.7991e-01, 8.8239e-01, -2.3102e+00, 0.0, 0.0),
    5: (-25.223, 1.2321e+00, -6.1114e+00, 3.3964e+01, -1.0067e+02, 1.4953e+02, 0.0, 0.0),
    7: (-46.718, -1.3727e-02, 1.7191e-01, -2.2111e+00, 7.7604e+00, -7.6453e+00, 0.0, 0.0),
    8: (0.0070345, -6.5908e-01, 6.7266e-01, -1.686e+00, 5.7576e-01, 5.9802e-01, 0.0, 0.0),
    9: (-25.818, -5.108e-01, -7.9304e-03, 1.7879e+00, -6.1541e+00, 7.8265e+00, -4.462e+00, 0.0),
    10: (-1.0458, 2.3786e-01, -1.116e+00, 4.1145e+00, -1.3464e+01, 1.8282e+01, -8.4487e+00, -5.193e-02),
    11: (-1.2922, 1.5412e+00, -4.2827e+00, 1.112e+01, -2.5472e+01, 3.0068e+01, -1.3076e+01, 0.0),
    12: (-7.9927, -1.1497e-01, 1.1913e+00, -2.6942e+00, 2.871e+00, -1.5945e+00, 4.4821e-01, -5.4489e-04),
    13: (-2.7647, -3.4006e-01, 3.6701e-01, -3.1573e-01, 1.7068e-01, -5.2156e-02, 8.3338e-03, 0.0),
    14: (-0.67508, -2.6766e-01, 1.4929e-01, -7.8417e-02, 2.7235e-02, -6.0454e-03, 7.7582e-04, -4.3836e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10317646B2/embodiment-8")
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
