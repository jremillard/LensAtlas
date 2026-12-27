"""US10782506B2/embodiment-3: miniature camera lens, 6 elements, 1.12 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.12 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.964, 0.5, (1.545, 56)),  # 1
    (2.616, 1.036, None),
    (-1.475, 0.798, (1.56, 45)),
    (-1.631, 0.082, None),
    (1.58, 0.364, (1.545, 56)),  # 5
    (-4.498, -0.026, None),
    (INF, 0.333, None),  # 7: stop
    (-100.0, 0.884, (1.545, 56)),
    (-0.606, 0.08, None),
    (-0.356, 0.22, (1.688, 18.7)),  # 10
    (-0.935, 0.114, None),
    (0.648, 0.271, (1.639, 23.5)),
    (0.89, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.444, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.97556, 8.6072e-02, -2.1978e-02, 2.8381e-03, -1.5018e-04, 0.0),
    2: (0.86927, 1.1879e-01, 3.7734e-02, 1.7197e-02, -1.2846e-02, 0.0),
    3: (-1.0256, -4.5856e-03, -4.6693e-02, 1.7391e-01, -8.7496e-02, 0.0),
    4: (2.1482, 1.498e-01, 1.733e-01, -4.504e-02, 5.0967e-01, 0.0),
    5: (3.253, -1.6627e-01, -2.6848e-01, 2.0968e-01, 0.0, 0.0),
    6: (49.995, -1.7469e-01, -8.1279e-02, 9.1083e-02, 2.5621e+00, 0.0),
    8: (-17.021, -3.08e-01, 6.0083e-01, -5.0777e+00, 8.8068e+00, 0.0),
    9: (-1.767, 6.018e-01, -4.4538e+00, 9.3229e+00, -8.9467e+00, 3.9855e+00),
    10: (-2.949, -5.8803e-01, 2.3192e+00, -7.0469e+00, 1.2369e+01, -7.9835e+00),
    11: (-3.146, -1.8358e-01, 1.7277e+00, -2.9542e+00, 2.4271e+00, -8.2578e-01),
    12: (-5.918, -2.7177e-01, 7.3054e-02, 1.4393e-02, 1.2347e-02, -7.915e-03),
    13: (-1.805, -6.1247e-01, 6.0525e-01, -5.1498e-01, 2.5819e-01, -5.0153e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782506B2/embodiment-3")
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
