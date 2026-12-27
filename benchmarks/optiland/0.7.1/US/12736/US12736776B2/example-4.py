"""US12736776B2/example-4: camera lens, 8 elements, 4.53 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.53 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.962, 0.677, (1.497, 81.6)),  # 1: stop
    (5.762, 0.127, None),
    (7.49, 0.22, (1.68, 18.2)),
    (4.686, 0.119, None),
    (6.535, 0.305, (1.535, 55.7)),  # 5
    (38.664, 0.343, None),
    (-44.486, 0.231, (1.65, 21.5)),
    (165.058, 0.309, None),
    (5.738, 0.272, (1.567, 37.4)),
    (4.132, 0.261, None),  # 10
    (6.113, 0.389, (1.544, 56)),
    (-4.468, 0.15, None),
    (-5.843, 0.224, (1.635, 24)),
    (-5.755, 0.846, None),
    (26.343, 0.264, (1.535, 55.7)),  # 15
    (1.659, 0.25, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    9: (-34.964, -2.066e-01, 3.435e-01, -1.096e+00, 1.016e+01, -1.031e+01, 7.15e+00, -3.218e+00, 7.887e-01, -6.554e-03, -5.732e-02, 1.556e-02, -1.412e-03),
    10: (-2.742, -2.558e-01, 3.908e-01, -1.396e+00, 1.18e+01, -1.234e+01, 9.37e+00, -5.151e+00, 2.024e+00, -5.532e-01, 9.966e-02, -1.063e-02, 5.074e-04),
    11: (5.475, -2.416e-02, 1.424e-01, -4.622e-01, 8.541e-01, -5.641e-01, 2.714e-01, -9.403e-02, 2.313e-02, -3.93e-03, 4.379e-04, -2.877e-05, 8.438e-07),
    12: (-10.384, 1.731e-02, 2.85e-01, -6.718e-01, 5.176e-01, -2.527e-01, 9.232e-02, -2.503e-02, 4.94e-03, -6.877e-04, 6.383e-05, -3.54e-06, 8.859e-08),
    13: (-0.097, 4.373e-02, 1.785e-01, -5.371e-01, 3.476e-01, -1.349e-01, 3.714e-02, -7.236e-03, 9.734e-04, -8.502e-05, 4.169e-06, -6.671e-08, -1.628e-09),
    14: (-14.269, 6.137e-02, 5.274e-02, -2.244e-01, 1.214e-01, -4.222e-02, 1.034e-02, -1.804e-03, 2.227e-04, -1.9e-05, 1.064e-06, -3.507e-08, 5.142e-10),
    15: (-7.792, -2.345e-01, 2.065e-01, -1.52e-01, 7.008e-03, -1.23e-03, 1.559e-04, -1.433e-05, 9.463e-07, -4.383e-08, 1.352e-09, -2.495e-11, 2.086e-13),
    16: (-5.825, -1.547e-01, 1.477e-01, -1.029e-01, 4.208e-03, -7.445e-04, 9.557e-05, -8.883e-06, 5.909e-07, -2.739e-08, 8.396e-10, -1.53e-11, 1.253e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736776B2/example-4")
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
