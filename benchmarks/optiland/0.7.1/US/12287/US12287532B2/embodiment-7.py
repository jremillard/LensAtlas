"""US12287532B2/embodiment-7: wide-angle lens, 6 elements, 2.63 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 2
EPD = 2.63 / 1.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.108, None),  # 1
    (INF, 0.115, None),  # 2: stop
    (-265.3588, 0.27, (1.566, 37.4)),
    (460.8295, 0.102, None),
    (-10.2227, 0.348, (1.61, 57.9)),  # 5
    (-1.3885, -0.215, None),
    (INF, 0.245, None),
    (-18.7587, 0.373, (1.705, 14)),
    (8.2709, 0.346, None),
    (-1.8616, 0.778, (1.529, 60.1)),  # 10
    (-0.9562, 0.162, None),
    (-8.8083, 0.285, (1.686, 18.4)),
    (261.7801, 0.174, None),
    (0.9203, 0.3, (1.639, 23.5)),
    (0.6192, 0.9, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.171, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    3: (-3.71831, -2.3027482e-01, -1.48565769e-01, 5.98689343e-01, -3.54388759e+00, 9.03509585e+00, -8.81026437e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-3.71831, -3.57324289e-01, -3.34990859e-01, -3.51790557e-01, 3.22130211e+00, -3.79497307e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-3.71831, -1.83422018e-01, -3.9068922e-01, -7.9941171e-01, 2.26514629e+00, 5.24189168e+00, -1.70668792e+01, 1.00317492e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.71831, -7.08457987e-02, -3.43024017e-01, -3.45907989e-01, 2.75333584e+00, -4.19741463e+00, 1.88767356e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-40.9007, -8.4787274e-02, -1.26520484e-01, -3.99590707e-01, 2.36174313e+00, -4.353232e+00, 3.16346564e+00, -3.99797056e-01, -3.11052154e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.60850194e-01, 2.00317197e-01, -4.79791355e-01, 7.26547808e-01, -6.6103928e-01, 3.31151875e-01, -7.02755456e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-5.38579, -7.8728193e-02, 2.2649531e-01, -4.34961396e-01, 4.49813247e-01, -2.36161797e-01, 6.37580076e-02, -7.13629186e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-3.28835, 5.69441692e-02, -5.06719388e-01, 8.5124925e-01, -9.34984932e-01, 6.86939182e-01, -3.21698945e-01, 8.62871905e-02, -9.58651388e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 6.44309162e-01, -1.05130135e+00, 1.02773103e+00, 1.79915494e-01, -3.54235763e+00, 7.80671722e+00, -9.81082189e+00, 8.15653338e+00, -4.68856817e+00, 1.87860008e+00, -5.15869817e-01, 9.25996359e-02, -9.78570041e-03, 4.61396002e-04),
    13: (-99.0, 2.3073899e-01, 3.24947539e-01, -1.35009088e+00, 1.74145708e+00, -1.2911996e+00, 6.03270993e-01, -1.78667373e-01, 3.23877438e-02, -3.26900073e-03, 1.40436637e-04, 0.0, 0.0, 0.0, 0.0),
    14: (-5.6496, -1.22720675e-01, -1.647999e-01, 3.63101949e-01, -4.49786523e-01, 3.20174443e-01, -1.32714414e-01, 3.28814406e-02, -4.81541448e-03, 3.85209118e-04, -1.29930003e-05, 0.0, 0.0, 0.0, 0.0),
    15: (-2.68108, -2.79601319e-01, 2.43898542e-01, -1.93130321e-01, 1.14004737e-01, -4.47911644e-02, 1.1489925e-02, -1.9088447e-03, 1.98511336e-04, -1.17691488e-05, 3.0396795e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287532B2/embodiment-7")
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
