"""US8743479B2/embodiment-5: miniature camera lens, 5 elements, 2.91 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.91 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.095, None),  # 1: stop
    (1.56237, 0.454, (1.544, 55.9)),
    (-46.5116, 0.196, None),
    (-31.727, 0.24, (1.64, 23.3)),
    (2.14521, 0.088, None),  # 5
    (10.9674, 0.453, (1.544, 55.9)),
    (-1.39771, 0.36, None),
    (-0.70547, 0.277, (1.64, 23.3)),
    (-0.75228, 0.199, None),
    (2.4456, 0.579, (1.535, 56.3)),  # 10
    (0.92544, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.491915, -1.8815e-02, 5.65578e-04, -3.41684e-01, 5.67501e-01, -1.18497e+00, 8.55185e-02, 0.0),
    3: (-1.0, -1.71726e-01, -1.75744e-02, -5.11963e-01, 4.00015e-01, -3.7265e-01, -1.22676e-01, 0.0),
    4: (3.0, -5.36205e-01, 6.70737e-01, -1.59528e+00, 1.31181e+00, 1.38079e-02, 7.84949e-02, 0.0),
    5: (-17.5471, -3.06253e-01, 3.74589e-01, -4.99372e-01, -7.81078e-03, 5.51586e-02, 8.90428e-03, 0.0),
    6: (-10.5212, -2.55552e-01, 1.17649e-02, 5.81047e-01, -1.95665e-01, -1.69685e+00, 2.99961e+00, -1.818e+00),
    7: (1.13459, 8.74539e-03, 3.20925e-02, 1.43316e-01, 6.53569e-01, -5.41568e-01, 1.39046e-01, 0.0),
    8: (-2.00439, 2.08121e-01, -7.31261e-01, 1.31451e+00, -1.21433e+00, 1.31763e-01, 4.41974e-01, -3.60085e-01),
    9: (-0.758144, 4.85978e-01, -3.86229e-01, 1.22432e-01, 1.90608e-01, -1.33932e-01, -1.53126e-01, 1.31735e-01),
    10: (-20.0, -2.20268e-01, 7.51003e-02, -5.29865e-02, 1.37488e-02, 6.29839e-03, -4.79716e-04, -6.61097e-04),
    11: (-6.1255, -1.07242e-01, 4.96128e-02, -2.3236e-02, 6.02179e-03, -8.37324e-04, 5.59087e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743479B2/embodiment-5")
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
