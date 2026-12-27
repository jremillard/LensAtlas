"""US8649113B1/table-36: wide-angle lens, 5 elements, 1.33 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.33 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.952, 0.386, (1.634, 23.8)),  # 1
    (0.559, 0.417, None),
    (INF, -0.026, None),  # 3: stop
    (1.391, 0.385, (1.544, 55.9)),
    (-1.901, 0.069, None),  # 5
    (-12.15, 0.25, (1.634, 23.8)),
    (2.012, 0.046, None),
    (-3.75, 0.454, (1.544, 55.9)),
    (-0.542, 0.03, None),
    (0.782, 0.3, (1.535, 56.3)),  # 10
    (0.498, 0.25, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.063, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.82723, 3.4809e-01, -2.8305e-01, 2.3083e+00, -4.5239e+00, 5.125e+00, 1.8237e-03, 0.0),
    2: (-3.8536, 3.5096e+00, -1.0256e+01, 8.3709e+01, -3.17e+02, 7.985e+02, -2.2843e-06, 0.0),
    4: (-8.2586, 3.0566e-01, -8.9168e+00, 8.18e+01, -4.7317e+02, -3.3583e-06, -2.9076e-06, 0.0),
    5: (16.662, -2.8052e+00, 4.4928e+00, -1.8993e-01, -3.1723e+01, -1.7572e-06, -2.9152e-06, 0.0),
    6: (7.7524, -4.6957e+00, 1.1208e+01, -2.8751e+01, 1.684e+02, -4.2654e+02, -2.8638e-06, 0.0),
    7: (-38.762, -1.2871e+00, 3.9137e+00, -5.7538e+00, -3.5685e-01, -3.1109e-03, 0.0, 0.0),
    8: (-80.092, 7.3309e-01, -3.1e+00, 1.576e+01, -5.5032e+01, 1.0942e+02, -9.9145e+01, 7.0737e+00),
    9: (-1.9871, -3.6917e-01, 4.8631e-01, 3.5242e+00, -4.53e+00, 3.3794e+00, 1.3347e+01, -2.5651e+01),
    10: (-0.67899, -1.682e+00, 2.4192e+00, -3.384e+00, 3.0924e+00, -2.2849e+00, 1.5042e+00, -4.7737e-01),
    11: (-3.4102, -8.3229e-01, 1.4623e+00, -2.0617e+00, 1.8511e+00, -1.063e+00, 3.8111e-01, -7.3569e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-36")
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
