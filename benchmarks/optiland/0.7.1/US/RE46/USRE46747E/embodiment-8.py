"""USRE46747E/embodiment-8: miniature camera lens, 5 elements, 2.94 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.94 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.148, None),  # 1: stop
    (1.07008, 0.449, (1.544, 55.9)),
    (9.3885, 0.03, None),
    (INF, 0.03, None),
    (84.6527, 0.24, (1.64, 23.3)),  # 5
    (3.2775, 0.219, None),
    (6.451, 0.256, (1.544, 55.9)),
    (6.8458, 0.337, None),
    (-2.56874, 0.282, (1.64, 23.3)),
    (-3.7654, 0.047, None),  # 10
    (1.23803, 0.593, (1.544, 55.9)),
    (1.05373, 0.4, None),
    (INF, 0.11, (1.516, 64.1)),
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.125115, -3.24904e-02, 8.31961e-02, -9.69593e-01, 1.70029e+00, -1.95301e+00, -1.40784e+00, 0.0),
    3: (14.3813, -3.46578e-01, 8.25956e-01, -2.88251e+00, 1.72981e+00, 8.05134e+00, -1.02407e+01, 0.0),
    5: (-90.0, -2.71748e-01, 1.45537e+00, -2.81983e+00, -9.98196e-01, 1.77489e+01, -1.73755e+01, 0.0),
    6: (-90.0, 2.01805e-01, 3.91515e-01, -7.55601e-01, 5.89497e+00, -2.12222e+01, 3.13853e+01, 0.0),
    7: (-16.2971, -5.12661e-01, -2.1839e-01, 2.80932e+00, -8.73332e+00, 1.29551e+00, 3.83345e+01, -5.539e+01),
    8: (-100.0, -2.44016e-01, -8.7837e-01, 2.90423e+00, -5.3189e+00, 4.94594e+00, -9.45588e-01, 0.0),
    9: (-90.0, 3.33352e-01, -1.51045e+00, 4.50617e+00, -1.73903e+01, 3.7307e+01, -4.09507e+01, 1.77252e+01),
    10: (-20.7918, -1.26866e-01, 1.52241e+00, -5.54351e+00, 8.99824e+00, -8.05875e+00, 3.84242e+00, -7.5472e-01),
    11: (-21.3912, -4.00253e-01, 2.66439e-01, -6.98977e-02, 1.61916e-03, 3.70311e-03, -8.23655e-04, 3.85845e-05),
    12: (-7.6874, -2.16002e-01, 1.10894e-01, -3.63247e-02, 4.7295e-03, 9.41363e-05, -4.20686e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46747E/embodiment-8")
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
