"""US12800881B2/embodiment-10: wide-angle lens, 6 elements, 3.22 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.22 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.2762, 1.28, (1.594, 26)),  # 1
    (32.8196, 2.092, None),
    (INF, 0.162, None),  # 3: stop
    (-24.3902, 1.106, (1.526, 56)),
    (-3.1997, 0.05, None),  # 5
    (-5.4101, 0.35, (1.616, 23.5)),
    (-18.8068, 0.317, None),
    (28.3942, 2.495, (1.54, 44.8)),
    (6.6145, 0.082, None),
    (3.8137, 2.5, (1.526, 56)),  # 10
    (-2.6788, -1.407, None),
    (INF, 1.457, None),
    (2.6202, 1.02, (1.616, 23.5)),
    (1.5703, 2.71, None),
    (INF, 0.4, (1.508, 64.2)),  # 15
    (INF, 0.141, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.654228, 2.54296e-02, -3.75318e-03, 5.34299e-04, -5.50008e-05, 3.75453e-06, -1.48602e-07, 2.5916e-09),
    2: (-23.4265, 2.98649e-02, -2.10384e-03, 1.4205e-04, 5.67497e-05, -5.42727e-06, 1.7029e-07, 0.0),
    4: (85.5887, 1.30502e-03, -2.12153e-03, 9.07389e-04, -8.06477e-04, 0.0, 0.0, 0.0),
    5: (-1.7973, -2.62556e-02, 3.64925e-03, -1.2059e-03, -4.03704e-04, 8.16994e-05, 0.0, 0.0),
    6: (-13.1415, -5.02004e-02, 1.30285e-02, -1.53155e-03, -8.71984e-04, 2.37606e-04, 0.0, 0.0),
    7: (-90.0, -3.38448e-02, 1.63523e-02, -3.05155e-03, 2.53406e-04, -5.74659e-06, 0.0, 0.0),
    8: (90.0, -2.31486e-02, 8.8016e-03, -1.50163e-03, 1.2972e-04, -4.66943e-06, 0.0, 0.0),
    9: (2.68325, -9.46858e-02, 2.73989e-02, -5.65656e-03, 7.71308e-04, -6.76072e-05, 3.43175e-06, -7.6195e-08),
    10: (-0.935733, -7.44584e-02, 2.32469e-02, -4.57407e-03, 5.76565e-04, -4.57832e-05, 2.05531e-06, -3.91664e-08),
    11: (-0.527807, 2.74534e-02, -5.09552e-03, 9.11259e-04, -1.13051e-04, 8.90665e-06, -4.01631e-07, 8.18709e-09),
    13: (-1.76444, -9.98184e-03, 1.68722e-03, -4.61794e-04, 6.33901e-05, -5.16194e-06, 2.52841e-07, -5.5056e-09),
    14: (-3.14638, 2.38086e-03, 1.11882e-04, -3.45109e-04, 7.36637e-05, -7.46123e-06, 3.79666e-07, -7.76285e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-10")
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
