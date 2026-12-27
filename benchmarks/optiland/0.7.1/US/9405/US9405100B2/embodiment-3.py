"""US9405100B2/embodiment-3: miniature camera lens, 6 elements, 4.2 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.217, None),  # 1: stop
    (2.37, 0.483, (1.543, 56.5)),
    (-21.803, 0.05, None),
    (2.747, 0.24, (1.65, 21.4)),
    (1.708, 0.338, None),  # 5
    (8.16, 0.461, (1.543, 56.5)),
    (5.785, 0.197, None),
    (305.985, 0.456, (1.543, 56.5)),
    (-2.31, 0.386, None),
    (-0.914, 0.285, (1.64, 23.3)),  # 10
    (-1.258, 0.192, None),
    (1.715, 0.9, (1.543, 56.5)),
    (1.431, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.25381, -4.3261e-04, 1.0703e-02, -1.6978e-02, 7.9623e-05, 2.8188e-02, -2.1606e-02, 0.0),
    3: (-20.0, -3.7924e-04, 6.4702e-02, -8.8112e-02, 3.305e-02, 6.1037e-03, -1.5862e-02, 0.0),
    4: (-19.708, -1.8028e-02, 2.8578e-02, -1.8991e-02, -3.901e-02, 1.7352e-02, -8.7443e-03, 0.0),
    5: (-5.5454, -3.3774e-02, 1.8018e-02, 3.8009e-02, -9.9688e-02, 5.4569e-02, -8.0099e-03, 0.0),
    6: (2.859, -5.5935e-02, -1.9881e-02, 1.5339e-02, 5.633e-03, -6.2692e-04, 0.0, 0.0),
    7: (-12.693, -6.6442e-02, 1.9509e-02, -4.5863e-02, 6.6107e-03, 4.0076e-03, 0.0, 0.0),
    8: (-20.0, -7.6005e-02, -3.8014e-03, 1.2471e-02, -2.7696e-02, -1.1912e-02, 3.4966e-02, -1.208e-02),
    9: (1.1076, -3.054e-02, -5.8796e-03, 8.1726e-03, 1.4417e-02, 7.0797e-04, -9.5575e-04, 0.0),
    10: (-3.7451, -3.9649e-02, -1.5555e-02, 6.4762e-02, -2.1115e-02, -4.0215e-03, 1.2756e-03, 2.4717e-04),
    11: (-0.78937, 1.0498e-01, -1.9811e-02, 8.4971e-03, 3.4516e-03, -1.0628e-03, -7.0899e-04, 1.871e-04),
    12: (-12.153, -1.1171e-01, 4.2713e-02, -2.1124e-02, 8.939e-03, -2.0697e-03, 2.3709e-04, -1.0734e-05),
    13: (-5.8456, -5.3577e-02, 1.5409e-02, -4.5079e-03, 9.5885e-04, -1.3318e-04, 1.0479e-05, -3.5225e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9405100B2/embodiment-3")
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
