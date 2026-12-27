"""US12468121B2/embodiment-4: wide-angle lens, 6 elements, 2.72 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.72 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.099, None),  # 1: stop
    (1.8795, 0.34, (1.545, 56.1)),
    (4.869, 0.046, None),
    (INF, 0.217, None),
    (-5.6977, 0.226, (1.639, 23.5)),  # 5
    (-199.5211, -0.054, None),
    (INF, 0.141, None),
    (3.9729, 0.731, (1.544, 56)),
    (-2.481, 0.305, None),
    (-0.7024, 0.259, (1.686, 18.4)),  # 10
    (-1.2829, 0.02, None),
    (2.7048, 0.382, (1.544, 56)),
    (-3.0461, 0.02, None),
    (0.7281, 0.28, (1.534, 56)),
    (0.5622, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.502, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-3.3544, 4.66077306e-02, -9.50375817e-02, 1.57670901e-01, -3.63126681e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (14.3628, -9.96218169e-02, -1.58218666e-01, 4.12632387e-02, -3.81350802e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-17.2434, -3.00928136e-01, 9.69104358e-02, -5.57277094e-01, 1.25035422e+00, -9.97947656e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (90.0, -4.37954102e-01, 4.44701728e-01, -6.2460844e-01, 1.13023624e+00, -6.99510252e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -1.18094949e-01, -7.72939057e-02, 3.01736472e-01, -2.3995831e-01, 1.60420388e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.578399, -1.19905643e-01, -1.31146923e-01, 8.09475709e-01, -1.86080851e+00, 2.08674107e+00, -1.13310424e+00, 2.35261137e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.01276, 1.84625538e-02, -6.66004029e-01, 4.62016458e+00, -1.25256941e+01, 1.92290793e+01, -1.83994948e+01, 1.15902479e+01, -4.89809561e+00, 1.30912289e+00, -1.69133941e-01, 0.0, 0.0, 0.0, 0.0),
    11: (-0.625918, -3.98448908e-01, 8.68669964e-01, -9.11481829e-01, 5.51080615e-01, -1.46588306e-01, 4.30889507e-03, 2.90175635e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-4.11035, 5.61982009e-03, 3.3668127e-01, -8.28649129e-01, 9.11008833e-01, -5.90529343e-01, 2.40589479e-01, -6.27532685e-02, 1.02945007e-02, -9.77708002e-04, 4.12550767e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-90.0, 2.52286093e-01, 1.92595237e-01, -9.34864791e-01, 1.14061659e+00, -7.66896312e-01, 3.22406207e-01, -8.60126068e-02, 1.3541595e-02, -8.79432474e-04, -6.8051466e-05, 1.55361667e-05, -7.76230574e-07, 0.0, 0.0),
    14: (-3.62287, 1.24743946e-01, -8.55781475e-01, 1.59436145e+00, -2.07251671e+00, 1.83653955e+00, -1.10544153e+00, 4.65123776e-01, -1.40523642e-01, 3.08996756e-02, -4.92852995e-03, 5.56765116e-04, -4.22336541e-05, 1.92658557e-06, -3.98543241e-08),
    15: (-2.1061, -2.0167456e-01, 5.24289824e-02, 2.18737041e-02, -4.30352364e-02, 4.098558e-02, -2.63643635e-02, 1.16021706e-02, -3.5216147e-03, 7.36610724e-04, -1.04191827e-04, 9.50573193e-06, -5.0412006e-07, 1.17891117e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468121B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
