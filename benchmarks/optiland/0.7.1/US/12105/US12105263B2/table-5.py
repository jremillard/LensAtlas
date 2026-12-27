"""US12105263B2/table-5: wide-angle lens, 7 elements, 2.76 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.76 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.065, None),  # 1: stop
    (2.667, 0.372, (1.545, 55.912)),
    (7.889, 0.094, None),
    (4.304, 0.241, (1.661, 20.412)),
    (2.554, 0.122, None),  # 5
    (8.411, 0.654, (1.545, 55.912)),
    (-8.553, 0.14, None),
    (-13.251, 0.25, (1.545, 55.912)),
    (-5.65, 0.1, None),
    (1.271, 0.2, (1.661, 20.412)),  # 10
    (1.31, 0.2, None),
    (2.747, 0.316, (1.545, 55.912)),
    (-11.079, 0.68, None),
    (10.82, 0.3, (1.545, 55.912)),
    (1.738, 0.29, None),  # 15
    (INF, 0.11, (1.517, 64.167)),
    (INF, 0.257, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.66766, -1.2185e-01, 4.1921e+00, -6.3724e+01, 5.5305e+02, -2.8981e+03, 9.3474e+03, -1.8157e+04, 1.9492e+04, -8.8862e+03),
    3: (84.638, -1.2455e-02, -9.0256e-01, 1.086e+01, -7.0457e+01, 2.7353e+02, -6.3998e+02, 8.7261e+02, -6.2665e+02, 1.7774e+02),
    4: (-80.061, -1.5074e-01, 1.7201e+00, -1.998e+01, 1.2518e+02, -4.7526e+02, 1.1216e+03, -1.6077e+03, 1.2795e+03, -4.33e+02),
    5: (-12.615, -1.1894e-01, 7.4443e-01, -4.0128e+00, 1.305e+01, -2.6949e+01, 3.5549e+01, -2.9245e+01, 1.3695e+01, -2.7838e+00),
    6: (53.241, -7.1864e-02, 3.3071e-01, -1.4957e+00, 4.853e+00, -1.0982e+01, 1.601e+01, -1.4315e+01, 7.1011e+00, -1.4852e+00),
    7: (37.752, -2.4983e-01, 5.1391e-01, -4.5838e-01, -1.1982e+00, 3.9292e+00, -5.2477e+00, 3.8262e+00, -1.5025e+00, 2.5162e-01),
    8: (49.544, -4.0179e-01, 1.6969e+00, -3.6903e+00, 4.6127e+00, -3.4993e+00, 1.5579e+00, -3.6433e-01, 3.8171e-02, -2.6883e-03),
    9: (-8.5432, -3.3209e-01, 1.1808e+00, -2.5955e+00, 3.4046e+00, -2.8289e+00, 1.5132e+00, -4.9669e-01, 8.9615e-02, -6.7736e-03),
    10: (-11.165, 3.4378e-01, -6.2179e-01, 6.5251e-01, -5.0796e-01, 2.7911e-01, -1.0796e-01, 2.8331e-02, -4.4708e-03, 3.1379e-04),
    11: (-12.893, 3.0699e-01, -5.4075e-01, 4.9679e-01, -3.2143e-01, 1.4689e-01, -4.7419e-02, 1.0614e-02, -1.4832e-03, 9.4951e-05),
    12: (-51.521, -2.779e-02, 1.5946e-01, -3.3717e-01, 3.7553e-01, -2.4853e-01, 9.9951e-02, -2.3934e-02, 3.1301e-03, -1.7166e-04),
    13: (-24.358, -6.1982e-02, 1.97e-01, -1.7915e-01, 9.3477e-02, -3.4856e-02, 9.7898e-03, -1.9176e-03, 2.2247e-04, -1.1152e-05),
    14: (-1.23917, -4.6273e-01, 3.7354e-01, -1.9605e-01, 6.6404e-02, -1.2383e-02, 7.2807e-04, 1.3759e-04, -2.5917e-05, 1.2674e-06),
    15: (-3.1927, -2.9589e-01, 2.0009e-01, -8.0352e-02, 2.043e-02, -3.3864e-03, 3.7257e-04, -2.7511e-05, 1.313e-06, -3.1479e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12105263B2/table-5")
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
