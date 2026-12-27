"""US10656380B2/embodiment-2: wide-angle lens, 7 elements, 1.92 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.92 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (70.761, 0.2, (1.669, 19.5)),  # 1
    (26.982, -0.012, None),
    (INF, 0.087, None),  # 3: stop
    (28.658, 0.2, (1.658, 36.9)),
    (28.351, 0.035, None),  # 5
    (1.827, 0.463, (1.544, 56)),
    (-2.28, 0.139, None),
    (-1.858, 0.2, (1.669, 19.5)),
    (-5.335, 0.133, None),
    (-0.866, 0.603, (1.544, 56)),  # 10
    (-0.575, 0.035, None),
    (3.862, 0.25, (1.669, 19.5)),
    (1.477, 0.035, None),
    (0.612, 0.272, (1.544, 56)),
    (0.52, 0.7, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, -3.523e-01, 5.6286e-01, -6.8195e+00, 4.4013e+01, -1.8714e+02, 4.5159e+02, -4.2019e+02),
    2: (-90.0, -6.1386e-01, 2.4008e+00, -2.8531e+01, 2.3442e+02, -1.1671e+03, 3.1978e+03, -3.2791e+03),
    4: (20.0, -8.448e-01, 6.4609e+00, -8.2055e+01, 6.0294e+02, -2.6074e+03, 5.821e+03, -4.8953e+03),
    5: (-90.0, -2.811e+00, 1.4783e+01, -9.7274e+01, 4.458e+02, -1.2546e+03, 1.7605e+03, -8.1179e+02),
    6: (-43.482, -2.0718e+00, 1.1905e+01, -1.0345e+02, 5.873e+02, -1.9556e+03, 3.3957e+03, -2.3564e+03),
    7: (5.1188, -1.9151e-01, -2.626e+00, 5.6174e+00, -7.7079e+00, 3.6686e+01, -1.161e+02, 1.0862e+02),
    8: (3.2777, -7.8536e-01, -2.2697e-01, -3.637e+01, 2.4295e+02, -6.2689e+02, 7.3061e+02, -3.1691e+02),
    9: (12.602, 4.6141e-02, -3.0605e+00, 8.8577e+00, -1.2646e+01, 1.0176e+01, -4.3398e+00, 7.4926e-01),
    10: (-8.7761, -9.0453e-01, 5.3567e+00, -1.6862e+01, 2.7176e+01, -2.3329e+01, 1.0343e+01, -1.8809e+00),
    11: (-1.8658, -3.5348e-02, -6.2094e-01, 2.3197e+00, -3.9461e+00, 3.3256e+00, -1.3039e+00, 1.8851e-01),
    12: (-90.0, 7.0311e-01, -1.0183e+00, 7.5656e-01, -3.3169e-01, 8.2069e-02, -1.0375e-02, 5.147e-04),
    13: (-0.75863, 3.0521e-01, -6.6195e-01, 5.4018e-01, -2.5539e-01, 7.0212e-02, -1.033e-02, 6.2686e-04),
    14: (-1.3179, -5.2291e-01, 5.1856e-01, -3.6837e-01, 1.4934e-01, -3.3074e-02, 3.7389e-03, -1.6845e-04),
    15: (-3.2132, -9.6757e-02, 6.3562e-02, -5.1666e-02, 2.4391e-02, -6.1336e-03, 7.6304e-04, -3.6649e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656380B2/embodiment-2")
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
