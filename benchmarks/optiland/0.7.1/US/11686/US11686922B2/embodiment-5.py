"""US11686922B2/embodiment-5: wide-angle lens, 7 elements, 2.93 mm, f/1.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.93 / 1.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.304, 0.389, (1.545, 56.1)),  # 1
    (-10.283, 0.112, None),
    (INF, -0.082, None),  # 3: stop
    (1.57, 0.21, (1.669, 19.5)),
    (1.364, 0.192, None),  # 5
    (6.182, 0.513, (1.544, 56)),
    (-4.467, -0.136, None),
    (INF, 0.293, None),
    (11.889, 0.257, (1.639, 23.5)),
    (5.495, 0.338, None),  # 10
    (-3.004, 0.574, (1.544, 56)),
    (-1.089, 0.03, None),
    (3.354, 0.377, (1.669, 19.5)),
    (2.272, 0.273, None),
    (1.821, 0.34, (1.566, 37.4)),  # 15
    (0.983, 0.6, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (47.191, 5.978e-02, -9.0988e-02, 1.423e-01, -1.1811e-01, 5.1087e-02, -9.7691e-03, 5.2145e-04, 0.0, 0.0),
    2: (0.0, -2.5167e-02, 2.2766e-01, -3.2852e-01, 2.6969e-01, -1.3252e-01, 3.542e-02, -2.6578e-03, 0.0, 0.0),
    4: (-3.7166, -2.3389e-01, 1.1199e-01, 1.4941e-01, -6.6392e-01, 7.368e-01, -2.6854e-01, 3.2243e-03, 0.0, 0.0),
    5: (-2.2717, -1.9189e-01, -3.5603e-01, 1.5987e+00, -3.6575e+00, 4.4375e+00, -2.5711e+00, 5.6837e-01, 0.0, 0.0),
    6: (24.883, 1.2316e-02, -5.3628e-02, -3.4593e-01, 1.1238e+00, -2.2522e+00, 2.4008e+00, -1.0017e+00, 0.0, 0.0),
    7: (-5.0288, -1.9318e-01, 3.0115e-01, -1.026e+00, 2.1103e+00, -2.6104e+00, 1.7391e+00, -4.9259e-01, 0.0, 0.0),
    9: (90.671, -3.8528e-01, 3.0422e-01, -1.1673e+00, 2.7005e+00, -3.2782e+00, 2.0371e+00, -4.9181e-01, 0.0, 0.0),
    10: (-23.132, -2.0547e-01, 2.063e-01, -6.4572e-01, 1.1365e+00, -1.1142e+00, 5.6532e-01, -1.1086e-01, 0.0, 0.0),
    11: (-21.381, -1.2105e-01, 7.2203e-01, -1.7655e+00, 2.4368e+00, -1.9644e+00, 7.73e-01, -2.6757e-02, -7.0685e-02, 1.4207e-02),
    12: (-1.9106, 2.4512e-01, -9.9375e-01, 2.6693e+00, -4.8859e+00, 5.9692e+00, -4.6915e+00, 2.2483e+00, -5.92e-01, 6.5245e-02),
    13: (0.0, 2.7018e-01, -7.7087e-01, 1.0101e+00, -9.4239e-01, 6.3287e-01, -2.9844e-01, 8.955e-02, -1.4713e-02, 9.8284e-04),
    14: (0.0, 1.6487e-01, -5.7344e-01, 6.2609e-01, -4.2265e-01, 1.8393e-01, -5.1672e-02, 9.0985e-03, -9.1529e-04, 4.0066e-05),
    15: (-8.2841, -1.3295e-01, -2.3715e-01, 3.2e-01, -1.6958e-01, 5.0231e-02, -8.9263e-03, 9.3675e-04, -5.2632e-05, 1.1802e-06),
    16: (-2.8344, -2.9037e-01, 1.7105e-01, -6.7397e-02, 2.2502e-02, -6.1676e-03, 1.1891e-03, -1.4317e-04, 9.5484e-06, -2.6891e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11686922B2/embodiment-5")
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
