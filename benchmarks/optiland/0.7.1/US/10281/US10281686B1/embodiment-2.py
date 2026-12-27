"""US10281686B1/embodiment-2: miniature camera lens, 7 elements, 4.482 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.482 / 1.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.44, None),  # 1: stop
    (1.785, 0.617, (1.544, 56)),
    (5.83, 0.03, None),
    (4.897, 0.285, (1.544, 56)),
    (5.165, 0.023, None),  # 5
    (4.786, 0.257, (2.002, 20.7)),
    (3.118, 0.283, None),
    (13.765, 0.364, (1.544, 56)),
    (-25.094, 0.528, None),
    (-16.867, 0.371, (1.883, 40.9)),  # 10
    (-34.94, 0.265, None),
    (3.16, 0.607, (1.544, 56)),
    (-11.016, 0.478, None),
    (-11.11349646, 0.31, (1.535, 56)),
    (1.80370555, 0.5, None),  # 15
    (INF, 0.21, (1.516, 64.16)),
    (INF, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28957, 1.9075e-03, 6.2517e-03, -1.3691e-02, 1.6258e-02, -9.3602e-03, 1.7957e-03, 1.7817e-04),
    3: (-12.035, -3.5773e-02, 5.9864e-02, -4.6632e-02, 1.557e-02, 0.0, 0.0, 0.0),
    4: (3.1016, -2.8544e-02, 6.7831e-02, -6.1038e-02, 1.8122e-02, 0.0, 0.0, 0.0),
    5: (13.261, -9.842e-02, 1.7868e-01, -3.2667e-01, 3.037e-01, -1.5375e-01, 3.7573e-02, -2.5874e-03),
    6: (12.502, -9.6832e-02, 1.3328e-01, -2.1443e-01, 2.4216e-01, -1.6482e-01, 6.3918e-02, -1.1171e-02),
    7: (6.4392, -4.4186e-02, 4.5138e-02, -7.5239e-02, 1.4369e-01, -1.7549e-01, 1.1573e-01, -3.3934e-02),
    8: (-13.166, -3.0939e-02, -1.194e-02, 1.083e-02, -1.1664e-01, 2.0838e-01, -1.7436e-01, 5.4723e-02),
    9: (99.0, -3.1601e-02, -1.4097e-02, 1.7237e-02, -6.9487e-02, 7.6289e-02, -4.228e-02, 9.0399e-03),
    10: (-99.1, -8.2737e-02, 3.5239e-02, -1.2217e-02, -5.5488e-03, 9.04e-03, -3.453e-03, 3.3646e-04),
    11: (-85.42, -1.2297e-01, 6.8684e-03, 6.1123e-02, -6.8812e-02, 3.9222e-02, -1.0919e-02, 1.1592e-03),
    12: (-2.9862, -2.0008e-03, -1.0677e-01, 8.4833e-02, -5.1267e-02, 2.0452e-02, -4.4324e-03, 3.8984e-04),
    13: (-25.294, 1.6135e-01, -1.4417e-01, 6.4271e-02, -1.8193e-02, 3.248e-03, -3.3875e-04, 1.5661e-05),
    14: (8.9246, -1.8707e-01, 1.1256e-01, -3.4178e-02, 6.1127e-03, -6.4303e-04, 3.6904e-05, -8.9411e-07),
    15: (-11.34, -1.0795e-01, 5.0184e-02, -1.5978e-02, 3.1447e-03, -3.5732e-04, 2.1465e-05, -5.2716e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10281686B1/embodiment-2")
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
