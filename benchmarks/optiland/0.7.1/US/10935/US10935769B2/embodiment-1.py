"""US10935769B2/embodiment-1: miniature camera lens, 6 elements, 4.262 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.262 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.6044, 0.791, (1.5267, 76.7)),  # 1: stop
    (3.9643, 0.14, None),
    (4.4698, 0.24, (1.671, 19.24)),
    (3.7659, 0.316, None),
    (19.2615, 0.332, (1.544, 56.04)),  # 5
    (36.133, 0.25, None),
    (6.9603, 0.334, (1.615, 25.96)),
    (3.6526, 0.277, None),
    (4.6225, 0.674, (1.544, 56.04)),
    (-2.1801, 0.363, None),  # 10
    (-2.9815, 0.342, (1.535, 56.11)),
    (2.2495, 0.3, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.481, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.35, 2.6813e-03, 4.5269e-02, -1.4748e-01, 3.1482e-01, -4.1436e-01, 3.3993e-01, -1.6922e-01, 4.6682e-02, -5.5705e-03),
    2: (8.6177, -5.3291e-02, -8.8059e-03, -3.3986e-03, 4.2844e-02, -1.5089e-01, 2.4087e-01, -2.1007e-01, 9.5711e-02, -1.8079e-02),
    3: (13.24, -9.104e-02, 6.6499e-02, -3.0571e-01, 1.0758e+00, -2.1732e+00, 2.6915e+00, -2.0233e+00, 8.4901e-01, -1.531e-01),
    4: (8.9649, -4.9221e-02, -4.4505e-02, 5.2925e-01, -2.2361e+00, 5.9517e+00, -9.7283e+00, 9.5442e+00, -5.1625e+00, 1.1903e+00),
    5: (-63.288, -5.5571e-02, -2.1362e-02, 2.0852e-01, -1.2489e+00, 3.6035e+00, -6.162e+00, 6.2719e+00, -3.5178e+00, 8.3767e-01),
    6: (-99.0, -9.0134e-02, -4.3151e-02, 5.2958e-01, -1.8925e+00, 3.5965e+00, -4.2158e+00, 3.0373e+00, -1.2376e+00, 2.1915e-01),
    7: (14.915, -2.6406e-01, 2.2064e-01, -2.1165e-01, 1.5848e-01, -1.2653e-01, 7.7363e-02, -2.5423e-02, 2.0944e-03, 3.8596e-04),
    8: (-25.813, -2.0819e-01, 1.4393e-01, -1.2371e-01, 1.0683e-01, -8.8737e-02, 5.8933e-02, -2.4026e-02, 5.127e-03, -4.395e-04),
    9: (-25.341, -2.844e-03, -6.7926e-02, 9.5051e-02, -8.9517e-02, 5.2955e-02, -2.0355e-02, 4.8921e-03, -6.5215e-04, 3.6289e-05),
    10: (-5.3166, 5.5898e-02, -8.7145e-02, 9.5077e-02, -5.7524e-02, 1.9964e-02, -4.1553e-03, 5.1907e-04, -3.6816e-05, 1.1893e-06),
    11: (-0.86893, -1.9178e-01, 1.2992e-01, -5.2232e-02, 1.9469e-02, -5.895e-03, 1.1941e-03, -1.4708e-04, 9.9698e-06, -2.8618e-07),
    12: (-20.471, -1.1021e-01, 6.1929e-02, -2.4475e-02, 6.1752e-03, -9.6369e-04, 7.6446e-05, -3.495e-07, -3.4634e-07, 1.5449e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935769B2/embodiment-1")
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
