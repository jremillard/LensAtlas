"""US12366728B2/embodiment-1: wide-angle lens, 5 elements, 1.309 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 1000.0
STOP = 5
EPD = 1.309 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.501, 0.3, (1.535, 55.751)),  # 1
    (0.784, 0.374, None),
    (1.077, 0.623, (1.661, 20.37)),
    (2.146, 0.22, None),
    (INF, 0.102, None),  # 5: stop
    (2.988, 0.831, (1.535, 55.751)),
    (-1.063, 0.05, None),
    (-2.916, 0.287, (1.661, 20.37)),
    (25.946, 0.27, None),
    (1.047, 0.964, (1.535, 55.751)),  # 10
    (2.571, 0.29, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 9.937e-02, -6.255e-02, -1.709e-02, 6.592e-02, -5.478e-02, 2.435e-02, -6.297e-03, 8.941e-04, -5.389e-05),
    2: (-1.438, 2.474e-01, -1.267e+00, 8.362e+00, -3.402e+01, 7.942e+01, -1.119e+02, 9.579e+01, -4.604e+01, 9.538e+00),
    3: (-0.1577, -8.695e-02, -3.478e-01, 4.259e+00, -2.588e+01, 8.687e+01, -1.71e+02, 2.015e+02, -1.322e+02, 3.705e+01),
    4: (1.887, 2.111e-01, 1.54e+00, -3.249e+01, 4.49e+02, -3.552e+03, 1.746e+04, -5.218e+04, 8.66e+04, -6.111e+04),
    6: (7.901, -6.801e-02, 7.344e-01, -1.435e+01, 1.289e+02, -7.162e+02, 2.486e+03, -5.276e+03, 6.283e+03, -3.218e+03),
    7: (0.4454, 6.444e-01, -1.221e+01, 8.469e+01, -3.618e+02, 1.012e+03, -1.878e+03, 2.242e+03, -1.569e+03, 4.903e+02),
    8: (-86.9, 3.021e-01, -1.071e+01, 6.881e+01, -2.675e+02, 6.751e+02, -1.122e+03, 1.182e+03, -7.062e+02, 1.806e+02),
    9: (-99.0, -1.872e-01, -1.639e+00, 9.201e+00, -2.613e+01, 4.677e+01, -5.492e+01, 4.123e+01, -1.793e+01, 3.435e+00),
    10: (-5.005, -1.131e-01, 1.04e-01, -5.969e-01, 1.73e+00, -2.734e+00, 2.552e+00, -1.41e+00, 4.265e-01, -5.448e-02),
    11: (-0.569, -2.744e-02, -1.155e-01, 6.248e-02, 5.955e-02, -1.091e-01, 7.303e-02, -2.574e-02, 4.711e-03, -3.525e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12366728B2/embodiment-1")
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
