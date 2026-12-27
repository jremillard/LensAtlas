"""US8339718B1/embodiment-7: miniature camera lens, 5 elements, 3.34 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.34 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.40144, 0.426, (1.544, 55.9)),  # 1
    (64.5452, 0.006, None),
    (INF, 0.079, None),  # 3: stop
    (-4.6725, 0.25, (1.634, 23.8)),
    (-13.8201, 0.432, None),  # 5
    (-3.1743, 0.25, (1.634, 23.8)),
    (-18.7236, 0.178, None),
    (-2.40449, 0.668, (1.544, 55.9)),
    (-0.67493, 0.083, None),
    (6.0737, 0.405, (1.544, 55.9)),  # 10
    (0.77835, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.379, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.03686, 2.79504e-01, -4.4842e-01, 3.73228e-01, -1.77527e-01, -9.70753e-01, -4.10824e-01, 1.49141e+00),
    2: (-1.0, -3.09574e-01, 4.85731e-01, -1.79422e+00, 3.83953e+00, -3.93405e+00, 1.03977e+00, 0.0),
    4: (-29.0, -2.93006e-01, 1.01696e+00, -2.09176e+00, 3.69732e+00, -1.41821e+00, -2.43807e+00, -7.49463e-04),
    5: (-1.0, -1.05373e-01, 4.77876e-01, 2.36327e-02, -2.56363e+00, 6.38885e+00, -5.05707e+00, 1.36913e-03),
    6: (6.94765, -5.841e-01, 2.50977e-01, 1.04437e-01, 6.57281e-01, -7.63185e-01, 4.92743e-01, -4.91015e-03),
    7: (10.0, -5.67986e-01, 7.99772e-01, -7.65057e-01, 8.3443e-01, -4.58229e-01, 1.25577e-01, 0.0),
    8: (-15.3176, -3.71876e-01, 9.64785e-01, -1.2036e+00, 1.0529e+00, -7.15917e-01, 2.56687e-01, -3.05899e-02),
    9: (-3.53211, -2.77664e-01, 5.02262e-01, -4.92757e-01, 4.03981e-01, -2.12186e-01, 3.70404e-02, 6.4133e-04),
    10: (0.0, -6.5525e-02, 7.84463e-03, 3.38241e-02, -4.43906e-02, 2.94581e-02, -1.00083e-02, 1.31853e-03),
    11: (-5.89595, -1.28404e-01, 1.09334e-01, -6.88197e-02, 2.62602e-02, -5.38047e-03, 4.40965e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8339718B1/embodiment-7")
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
