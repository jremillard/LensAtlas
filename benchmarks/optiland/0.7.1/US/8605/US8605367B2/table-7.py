"""US8605367B2/table-7: miniature camera lens, 5 elements, 1.8 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.8 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (0.83498, 0.335, (1.544, 55.9)),
    (-21.3507, 0.07, None),
    (-5.9271, 0.22, (1.634, 23.8)),
    (1.80412, 0.1, None),  # 5
    (3.7837, 0.298, (1.544, 55.9)),
    (-18.615, 0.077, None),
    (-2.68887, 0.33, (1.544, 55.9)),
    (-0.46256, 0.075, None),
    (-6.3618, 0.245, (1.535, 56.3)),  # 10
    (0.47155, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.527995, 1.47359e-01, -4.64638e-01, 6.25308e+00, -4.71791e+01, 6.41626e-09, 0.0, 0.0),
    3: (-1.0, -2.84796e-01, -5.93503e+00, 2.06027e+01, -1.12665e+02, -1.91662e-07, 0.0, 0.0),
    4: (-90.0, -8.14549e-01, -4.31496e+00, -3.75e+00, 3.27216e+01, -1.91575e+02, 0.0, 0.0),
    5: (9.09022, -4.04063e-01, -1.47071e+00, 2.96331e+00, -7.90518e+00, -8.58307e-07, 0.0, 0.0),
    6: (-50.5883, -1.52834e-01, -1.76867e+00, 3.85827e+00, 3.78816e+00, -6.39031e+01, 0.0, 0.0),
    7: (1.0, -2.15637e-01, -1.29295e+00, -5.21609e+00, -4.71082e+00, 3.18331e+01, 0.0, 0.0),
    8: (17.7871, 2.14096e-01, -6.82614e-01, 3.92507e+01, -3.96045e+02, 1.70329e+03, -3.72966e+03, 3.28928e+03),
    9: (-3.31996, -4.38731e-01, 8.16921e-01, 1.79339e+01, -4.63389e+01, -3.035e+01, 1.79816e+02, -1.34425e+02),
    10: (-90.0, -2.0402e+00, 7.44776e+00, -1.8311e+01, 2.80099e+01, -2.70918e+01, 1.60342e+01, -4.01492e+00),
    11: (-5.87567, -1.18656e+00, 3.67354e+00, -8.53587e+00, 1.28293e+01, -1.2158e+01, 6.43635e+00, -1.43141e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605367B2/table-7")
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
