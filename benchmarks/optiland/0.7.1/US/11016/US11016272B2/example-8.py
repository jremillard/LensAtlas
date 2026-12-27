"""US11016272B2/example-8: miniature camera lens, 9 elements, 5.8 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.8 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.653, 0.662, (1.5443, 55.9)),  # 1
    (43.434, 0.04, None),  # 2: stop
    (4.181, 0.276, (1.6707, 19.2)),
    (2.728, 0.423, None),
    (14.68, 0.547, (1.5443, 55.9)),  # 5
    (-13.286, 0.129, None),
    (-12.003, 0.375, (1.5443, 55.9)),
    (-9.497, 0.206, None),
    (-13.718, 0.265, (1.5443, 55.9)),
    (-18.445, 0.05, None),  # 10
    (-15.366, 0.321, (1.5443, 55.9)),
    (-5.113, 0.073, None),
    (-3.881, 0.265, (1.6707, 19.2)),
    (-4.231, 0.196, None),
    (-12.893, 0.8, (1.5443, 55.9)),  # 15
    (-21.566, 0.535, None),
    (62.744, 0.765, (1.5443, 55.9)),
    (2.546, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.522, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.02946, -2.563e-03, -1.649e-03, 1.166e-03, -1.044e-03, 3.209e-04, 6.07e-05, -3.576e-05),
    2: (0.0, -1.994e-02, 2.742e-02, -1.928e-02, 6.64e-03, -6.688e-04, 3.147e-05, -7.009e-05),
    3: (-5.839, -4.125e-02, 3.256e-02, -2.154e-02, 5.737e-03, 2.367e-03, -1.68e-03, 2.128e-04),
    4: (-9.739, 1.933e-02, -2.544e-02, 1.551e-02, -7.622e-03, 3.276e-03, 5.081e-04, -3.735e-04),
    5: (0.0, -1.056e-02, -8.155e-03, 5.716e-03, -8.53e-03, 6.37e-03, 7.315e-04, -7.88e-04),
    6: (0.0, -2.912e-02, -1.542e-02, 1.42e-03, 2.19e-03, 4.396e-04, 5.134e-04, -2.169e-04),
    7: (0.0, -3.577e-02, -1.505e-02, 4.866e-03, 3.375e-04, 4.119e-04, 1.732e-04, -5.29e-05),
    8: (0.0, -3.882e-02, -1.58e-02, 1.465e-03, 2.086e-03, 8.218e-05, -3.368e-04, 2.193e-05),
    9: (0.0, -1.852e-02, -3.462e-02, -9.709e-04, 6.087e-04, 9.767e-04, 3.618e-04, -3.647e-04),
    10: (0.0, -5.683e-02, -1.822e-02, 6.578e-04, 2.707e-03, 1.797e-04, -1.608e-04, 3.077e-05),
    11: (0.0, -8.87e-02, -6.111e-03, 7.671e-03, 1.063e-03, 1.757e-04, 4.485e-05, -7.992e-05),
    12: (0.0, -4.02e-02, 8.729e-03, -2.971e-05, 4.499e-04, 6.343e-05, -1.129e-05, -1.281e-05),
    13: (1.521, -2.949e-02, 3.226e-02, -1.597e-02, 5.268e-03, -1.002e-03, 9.8e-05, -2.626e-06),
    14: (-10.06, -2.214e-02, 1.842e-02, -1.123e-02, 3.65e-03, -5.106e-04, 2.445e-05, 3.469e-07),
    15: (0.5888, 2.378e-02, -1.322e-02, -3.466e-05, 4.148e-04, -1.056e-04, 3.079e-05, -3.031e-06),
    16: (0.0, 1.172e-02, -2.451e-03, -6.775e-04, 1.926e-04, -1.343e-05, -4.784e-09, 2.064e-08),
    17: (9.633, -7.846e-02, 1.807e-02, -2.255e-03, 2.127e-04, -1.506e-05, 6.413e-07, -1.215e-08),
    18: (-4.676, -5.069e-02, 1.433e-02, -2.879e-03, 3.597e-04, -2.626e-05, 1.026e-06, -1.657e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016272B2/example-8")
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
