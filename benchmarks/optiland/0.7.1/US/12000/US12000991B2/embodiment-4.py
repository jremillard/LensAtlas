"""US12000991B2/embodiment-4: wide-angle lens, 5 elements, 1.87 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.87 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (-206.9965, 0.391, (1.544, 56)),  # 1
    (1.0691, 0.531, None),
    (1.0874, 0.905, (1.566, 37.4)),
    (2.0933, 0.164, None),
    (INF, 0.021, None),  # 5: stop
    (2.9624, 0.663, (1.507, 70.5)),
    (-1.3693, 0.131, None),
    (INF, 0.243, None),
    (10.8004, 0.28, (1.679, 18.4)),
    (1.6229, 0.236, None),  # 10
    (0.9198, 0.832, (1.544, 56)),
    (1.8849, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.427, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (-90.0, 2.65766e-02, 3.71475e-03, -6.86938e-03, 3.13749e-03, -7.37748e-04, 9.03879e-05, -4.4627e-06, 0.0, 0.0, 0.0),
    2: (-0.855313, -1.26447e-01, 4.69931e-03, 1.51468e-01, -3.13601e-01, 2.8222e-01, -1.32749e-01, 3.21006e-02, -3.11528e-03, 0.0, 0.0),
    3: (-2.57752, 3.14532e-03, -3.50405e-02, -2.54212e-01, 3.44112e-01, -1.51142e-01, 2.19093e-02, 0.0, 0.0, 0.0, 0.0),
    4: (9.21864, -4.26146e-02, -1.16666e-01, 2.9483e-01, 5.32281e-01, -2.08194e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-5.23172, -1.67147e-03, 2.29377e-01, -2.21243e+00, 7.81291e+00, -1.61463e+01, 1.25673e+01, 0.0, 0.0, 0.0, 0.0),
    7: (1.93289, -5.01038e-02, -1.15033e+00, 8.76407e+00, -3.68796e+01, 8.62349e+01, -1.04997e+02, 5.24122e+01, 0.0, 0.0, 0.0),
    9: (0.0, -1.13848e+00, 5.32136e+00, -2.57742e+01, 8.75465e+01, -2.12549e+02, 3.40712e+02, -3.27062e+02, 1.54009e+02, -2.01156e+01, 0.0),
    10: (-56.0081, -6.08627e-01, 1.61143e+00, -3.17856e+00, 3.76522e+00, -2.65724e+00, 1.01881e+00, -1.59933e-01, 0.0, 0.0, 0.0),
    11: (-7.39328, -1.15825e-01, 1.33999e-01, -8.22634e-02, 2.66329e-02, -3.547e-03, -3.42591e-04, 1.79118e-04, -2.17607e-05, 8.91829e-07, 0.0),
    12: (-1.14056, -1.67666e-01, 7.54275e-02, -1.20062e-02, -4.68719e-03, 2.63707e-03, -4.84804e-04, 2.62545e-05, 3.09592e-06, -4.71231e-07, 1.71991e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12000991B2/embodiment-4")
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
