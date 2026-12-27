"""USRE46747E/embodiment-6: miniature camera lens, 5 elements, 2.87 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.87 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.07869, 0.424, (1.544, 55.9)),  # 1
    (-32.975, -0.006, None),
    (INF, 0.06, None),  # 3: stop
    (-71.4286, 0.23, (1.64, 23.3)),
    (2.37417, 0.192, None),  # 5
    (8.407, 0.314, (1.544, 55.9)),
    (-34.3936, 0.305, None),
    (-1.30033, 0.272, (1.64, 23.3)),
    (-2.01325, 0.03, None),
    (1.3145, 0.78, (1.544, 55.9)),  # 10
    (1.15208, 0.4, None),
    (INF, 0.15, (1.516, 64.1)),
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.359454, -3.4204e-02, 2.76864e-02, -8.20722e-01, 7.92109e-01, -2.11137e+00, 6.5942e-01, 0.0),
    2: (-1.0, -3.59393e-01, 1.06309e+00, -2.68042e+00, 2.18211e+00, -4.24482e-01, -1.61826e-01, 0.0),
    4: (0.0, -2.61149e-01, 2.20847e+00, -4.6008e+00, 5.04622e+00, -4.21843e-01, 2.70839e-01, 0.0),
    5: (2.3237, -9.54178e-02, 1.69539e+00, -3.0473e+00, 4.14315e+00, -1.72994e-01, 1.9208e-01, 0.0),
    6: (-30.0, -4.07777e-01, -4.62508e-03, 1.23933e+00, -1.24872e+00, -3.03682e+00, 5.86777e+00, -3.70015e+00),
    7: (3.0, -1.66431e-01, -5.15883e-01, 1.03001e+00, -1.01121e-01, -8.08239e-02, -6.63675e-01, 0.0),
    8: (-18.6979, 2.73519e-01, -1.53053e+00, 1.85234e+00, -9.12899e-01, 2.7468e-01, -2.77521e-01, 2.36114e-02),
    9: (0.346619, 2.23431e-01, -4.85894e-01, 1.23076e-01, 3.83642e-01, -9.03108e-02, -3.17706e-01, 1.68134e-01),
    10: (-19.2615, -3.53679e-01, 1.91012e-01, -5.24341e-02, 9.74909e-03, 5.16568e-03, -3.02811e-03, 3.15619e-04),
    11: (-7.83557, -1.33232e-01, 7.22731e-02, -3.47368e-02, 1.05131e-02, -2.16016e-03, 2.27599e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46747E/embodiment-6")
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
