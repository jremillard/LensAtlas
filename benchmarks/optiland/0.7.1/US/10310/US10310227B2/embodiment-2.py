"""US10310227B2/embodiment-2: miniature camera lens, 7 elements, 3.88 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.88 / 1.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.663, 0.529, (1.545, 56)),  # 1
    (-66.131, 0.09, None),
    (INF, -0.06, None),  # 3: stop
    (2.084, 0.2, (1.66, 20.4)),
    (1.376, 0.242, None),  # 5
    (3.869, 0.563, (1.544, 55.9)),
    (-15.764, -0.02, None),
    (INF, 0.288, None),
    (-49.354, 0.214, (1.639, 23.5)),
    (-20.37, 0.443, None),  # 10
    (-10.833, 0.689, (1.544, 55.9)),
    (-2.006, 0.05, None),
    (9.514, 0.282, (1.66, 20.4)),
    (3.862, 0.631, None),
    (-5.939, 0.2, (1.544, 55.9)),  # 15
    (2.278, 0.15, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.96159, 1.834e-03, 8.8693e-03, -2.817e-02, 4.0939e-02, -3.0138e-02, 1.1666e-02, -1.9079e-03, 0.0, 0.0),
    2: (-5.511, 7.7153e-02, -1.144e-01, 1.6655e-01, -1.6166e-01, 9.8451e-02, -3.3405e-02, 4.5478e-03, 0.0, 0.0),
    4: (-0.4, -9.1919e-02, 2.3727e-02, 6.8011e-03, -4.0637e-02, 3.6691e-02, -1.5085e-02, 2.3794e-03, 0.0, 0.0),
    5: (-0.62328, -1.6251e-01, 1.4421e-01, -1.4706e-01, 8.8538e-02, -2.8292e-02, 1.87e-03, 1.2944e-03, 0.0, 0.0),
    6: (-6.5882, 2.9884e-02, 5.3652e-02, -1.2983e-01, 2.2033e-01, -2.1914e-01, 1.1466e-01, -2.5099e-02, 0.0, 0.0),
    7: (-57.411, -4.0991e-02, -2.0782e-02, 9.0965e-02, -1.5651e-01, 1.4645e-01, -7.0915e-02, 1.3196e-02, 0.0, 0.0),
    9: (-6.0793, -1.6246e-01, 2.2903e-02, -6.9392e-02, 1.1604e-01, -7.4473e-02, 1.4366e-02, 2.4529e-03, 0.0, 0.0),
    10: (0.0000000000000000000000000000082604, -1.3828e-01, -1.4042e-02, 1.6066e-02, -3.5655e-02, 9.52e-02, -1.0104e-01, 4.744e-02, -8.1877e-03, 0.0),
    11: (-46.232, -1.4429e-02, 7.6852e-02, -4.969e-01, 1.0983e+00, -1.518e+00, 1.336e+00, -7.3429e-01, 2.3172e-01, -3.2936e-02),
    12: (-10.316, 1.6315e-01, -7.3583e-01, 1.5715e+00, -2.2872e+00, 2.2249e+00, -1.4257e+00, 5.7559e-01, -1.3231e-01, 1.3154e-02),
    13: (-36.614, 1.643e-01, -7.6726e-01, 1.3774e+00, -1.7436e+00, 1.5305e+00, -9.0246e-01, 3.3789e-01, -7.21e-02, 6.6327e-03),
    14: (-5.5111, -3.7474e-02, -1.1991e-01, 1.1759e-01, -5.7717e-02, 1.0877e-02, 3.3624e-03, -2.3242e-03, 4.7756e-04, -3.465e-05),
    15: (-89.973, -3.5966e-01, 2.9494e-01, -2.3382e-01, 1.3599e-01, -4.7345e-02, 8.8603e-03, -6.5127e-04, -2.8236e-05, 5.0525e-06),
    16: (-19.377, -1.5053e-01, 9.9434e-02, -5.3908e-02, 2.2071e-02, -6.2353e-03, 1.1422e-03, -1.2893e-04, 8.1634e-06, -2.2243e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310227B2/embodiment-2")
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
