"""US8743478B2/table-13: miniature camera lens, 5 elements, 4.48 mm, f/3.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.48 / 3.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.708317, 0.562, (1.544, 55.9)),  # 1
    (-58.91767, 0.073, None),
    (INF, 0.074, None),  # 3: stop
    (8.998329, 0.382, (1.634, 23.8)),
    (2.001436, 0.209, None),  # 5
    (-7.567571, 0.78, (1.535, 56.3)),
    (-2.111134, 0.304, None),
    (35.714286, 0.425, (1.607, 26.6)),
    (-54.020176, 0.59, None),
    (-12.56829, 0.786, (1.535, 56.3)),  # 10
    (2.442242, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.501344, 5.80923e-04, 1.34203e-02, -2.00447e-02, 4.06848e-02, -2.04723e-02, 0.0, 0.0),
    2: (20.0, -1.71929e-02, 3.53134e-02, 5.17815e-02, -1.61866e-01, 1.08002e-01, 0.0, 0.0),
    4: (-33.7287, -1.44558e-01, 1.29822e-01, -1.90141e-01, 3.8692e-01, -4.36764e-01, 0.0, 0.0),
    5: (0.638742, -1.51931e-01, 5.71148e-02, -3.69484e-02, 4.24833e-02, 1.50909e-01, 0.0, 0.0),
    6: (8.0494, -9.03802e-02, -2.40787e-01, 5.80249e-01, -1.41041e+00, 1.57713e+00, 0.0, 0.0),
    7: (-2.16113, -1.17821e-01, -4.73365e-02, 3.98001e-02, -2.31086e-03, 3.92033e-03, 0.0, 0.0),
    8: (-20.0, -3.53736e-02, -4.98915e-02, 8.36341e-02, -1.80145e-02, -1.20726e-02, 3.69488e-03, 0.0),
    9: (20.0, -1.69724e-02, -3.10401e-02, 7.6111e-02, -4.39385e-02, 1.22644e-02, -1.8895e-03, 0.0),
    10: (-20.0, -2.17953e-01, 3.93066e-02, 1.48074e-02, -3.43509e-03, -3.48487e-03, -7.06487e-04, 4.15543e-04),
    11: (-11.1424, -9.99872e-02, 2.98735e-02, -6.86161e-03, 6.3219e-04, 3.29092e-05, -2.07173e-05, 1.55927e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743478B2/table-13")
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
