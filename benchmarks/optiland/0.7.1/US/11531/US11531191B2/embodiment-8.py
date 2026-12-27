"""US11531191B2/embodiment-8: wide-angle lens, 8 elements, 6.89 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 2000.0
STOP = 1
EPD = 6.89 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.511, None),  # 1: stop
    (3.025, 0.622, (1.545, 56.1)),
    (5.563, 0.315, None),
    (7.521, 0.335, (1.66, 20.4)),
    (4.584, 0.378, None),  # 5
    (INF, -0.329, None),
    (6.069, 0.705, (1.544, 56)),
    (-52.094, 0.613, None),
    (-86.66, 0.386, (1.679, 18.4)),
    (-47.858, 0.47, None),  # 10
    (-3.965, 0.452, (1.582, 30.2)),
    (-7.621, 0.118, None),
    (3.058, 0.598, (1.544, 56)),
    (4.135, 0.836, None),
    (4.367, 0.648, (1.544, 56)),  # 15
    (22.689, 0.68, None),
    (14.239, 0.663, (1.544, 56)),
    (2.458, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.226, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.5124, -1.9122e-03, -7.8891e-04, 1.3285e-05, -6.3881e-05, -1.7461e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-3.2523, 8.4051e-04, -8.1092e-05, -9.0027e-04, 3.3892e-04, -1.6097e-04, 2.9329e-05, 0.0, 0.0, 0.0),
    4: (-0.22963, -1.7817e-02, 1.7143e-03, -5.097e-04, 6.4719e-04, -4.4314e-04, 1.5538e-04, -1.7891e-05, 0.0, 0.0),
    5: (-10.809, -4.1519e-03, 2.0628e-03, -7.5996e-03, 6.665e-03, -2.9479e-03, 7.016e-04, -6.7591e-05, 0.0, 0.0),
    7: (-0.28994, 2.5033e-04, 6.7785e-03, -1.2668e-02, 9.4276e-03, -3.7084e-03, 7.6343e-04, -6.2784e-05, 0.0, 0.0),
    8: (28.286, 1.8091e-04, -2.6172e-03, 4.1259e-03, -3.0549e-03, 1.3133e-03, -3.1137e-04, 3.0938e-05, 0.0, 0.0),
    9: (99.0, -1.1853e-02, -4.9134e-03, -7.2475e-04, 6.4047e-04, -2.0271e-04, 1.2319e-05, 2.3173e-06, 0.0, 0.0),
    10: (99.0, 4.3672e-03, -1.3396e-02, 7.4244e-03, -3.7372e-03, 1.2927e-03, -2.843e-04, 3.5159e-05, -1.7582e-06, 0.0),
    11: (-0.013206, 5.5086e-02, -4.0114e-02, 1.9688e-02, -6.2605e-03, 1.2915e-03, -1.6901e-04, 1.301e-05, -4.5998e-07, 0.0),
    12: (-0.047034, 1.6929e-02, -2.0633e-02, 8.3182e-03, -2.0074e-03, 3.2669e-04, -3.333e-05, 1.85e-06, -4.1875e-08, 0.0),
    13: (-12.328, 9.7e-03, -2.7388e-03, 5.9911e-04, -2.211e-04, 4.5487e-05, -5.1185e-06, 3.2137e-07, -1.0517e-08, 1.3926e-10),
    14: (-4.2706, -2.3495e-02, 1.3422e-02, -4.0119e-03, 6.6968e-04, -6.9592e-05, 4.5676e-06, -1.824e-07, 4.0169e-09, -3.7215e-11),
    15: (-1.0075, 2.8572e-03, -5.1299e-03, 9.1519e-04, -1.553e-04, 1.8739e-05, -1.3068e-06, 5.0822e-08, -1.031e-09, 8.5229e-12),
    16: (7.9337, 2.5635e-02, -7.7153e-03, 8.865e-04, -5.4698e-05, 1.8634e-06, -2.8805e-08, -1.0693e-10, 9.3579e-12, -8.1721e-14),
    17: (0.088355, -4.7181e-02, 9.6238e-03, -1.0377e-03, 6.8024e-05, -2.8654e-06, 7.8406e-08, -1.3523e-09, 1.3391e-11, -5.8157e-14),
    18: (-6.2829, -2.2958e-02, 4.0298e-03, -4.2822e-04, 2.9076e-05, -1.3001e-06, 3.781e-08, -6.8382e-10, 6.9641e-12, -3.0491e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11531191B2/embodiment-8")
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
