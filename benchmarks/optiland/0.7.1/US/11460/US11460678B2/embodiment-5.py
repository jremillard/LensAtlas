"""US11460678B2/embodiment-5: wide-angle lens, 7 elements, 1.86 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.86 / 2.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (200.0, 0.54, (1.545, 56.1)),  # 1
    (1.236, 0.83, None),
    (2.837, 0.98, (1.639, 23.5)),
    (4.942, 0.173, None),
    (INF, -0.06, None),  # 5: stop
    (2.361, 0.518, (1.545, 56.1)),
    (-2.943, -0.03, None),
    (INF, 0.161, None),
    (179.86, 0.607, (1.544, 56)),
    (-2.788, 0.075, None),  # 10
    (-2.764, 0.385, (1.639, 23.5)),
    (4.265, 0.014, None),
    (INF, 0.108, None),
    (1.764, 0.764, (1.544, 56)),
    (-174.409, 0.294, None),  # 15
    (1.09, 0.459, (1.534, 55.9)),
    (0.948, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.463, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-60.652, 5.9753e-02, -2.6548e-02, 6.8969e-03, -1.0445e-03, 8.5299e-05, -2.8537e-06, 0.0, 0.0, 0.0),
    2: (-1.0, 1.1076e-01, 6.9375e-02, -8.9176e-02, -2.7718e-03, 5.1774e-02, -2.1019e-02, 0.0, 0.0, 0.0),
    3: (-4.8463, -1.5175e-04, -1.7122e-02, -7.8013e-04, 4.439e-03, -4.1565e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-96.0, 1.062e-01, -2.9826e-01, 1.5175e+00, -3.1583e+00, 3.013e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -6.1458e-02, 2.3851e-01, -8.601e-01, 1.8355e+00, -1.1327e+00, 0.0, 0.0, 0.0, 0.0),
    7: (-30.055, -3.7298e-01, 2.4104e-01, 2.058e-01, -1.3576e+00, 1.807e+00, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.4386e-01, 3.3637e-01, -1.542e+00, 4.9629e+00, -9.2144e+00, 8.0885e+00, -2.2425e+00, 0.0, 0.0),
    10: (0.0, -3.4462e-01, 1.09e+00, -6.7084e+00, 2.2912e+01, -4.6965e+01, 5.2417e+01, -2.4018e+01, -3.9923e+00, 5.397e+00),
    11: (6.1849, -4.7486e-01, 1.7083e+00, -8.0368e+00, 2.6183e+01, -5.4905e+01, 6.7668e+01, -4.4176e+01, 1.1876e+01, 0.0),
    12: (0.0, -3.53e-01, 3.125e-01, -4.267e-02, -2.0642e-01, 2.1723e-01, -8.5179e-02, 9.6073e-03, 1.0206e-03, 0.0),
    14: (0.0, -1.1955e-01, -9.9219e-02, 2.3353e-01, -2.5393e-01, 1.6464e-01, -6.5866e-02, 1.5527e-02, -1.8928e-03, 7.7388e-05),
    15: (0.0, 1.8654e-02, 7.6798e-02, -2.4619e-01, 2.7858e-01, -1.8e-01, 7.1811e-02, -1.7404e-02, 2.3423e-03, -1.3403e-04),
    16: (-1.0, -3.7386e-01, 1.4779e-01, -6.8513e-02, 1.3824e-02, -1.4726e-03, 2.2561e-03, -1.0695e-03, 1.8463e-04, -1.1119e-05),
    17: (-1.0, -3.9351e-01, 2.2702e-01, -1.1522e-01, 4.4671e-02, -1.2562e-02, 2.4372e-03, -3.0436e-04, 2.183e-05, -6.8144e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-5")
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
