"""US8760776B2/embodiment-2: miniature camera lens, 4 elements, 1.83 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.83 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.085, None),  # 1: stop
    (0.7376, 0.339, (1.544, 55.9)),
    (3.4548, 0.108, None),
    (-40.0, 0.2, (1.634, 23.8)),
    (2.1315, 0.152, None),  # 5
    (-1.96365, 0.382, (1.544, 55.9)),
    (-0.38061, 0.045, None),
    (-89.285714, 0.2, (1.544, 55.9)),
    (0.442332, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.421401, 1.40093e-01, -1.69183e+00, 1.63735e+01, -8.41605e+01, 0.0, 0.0, 0.0),
    3: (-72.0801, -7.28454e-01, -4.37255e+00, -2.27535e-01, -1.31259e+01, 0.0, 0.0, 0.0),
    4: (1.0, -1.95851e+00, -3.25869e+00, -1.95248e+01, 2.7833e+02, -5.42223e+02, 0.0, 0.0),
    5: (15.6204, -7.43681e-01, -2.53624e+00, 1.20808e+01, 0.0, 0.0, 0.0, 0.0),
    6: (14.7558, 7.59983e-01, 6.15507e-01, 2.8405e+01, -3.71676e+02, 1.7639e+03, -3.85025e+03, 2.82114e+03),
    7: (-4.03453, -5.98845e-01, 2.91641e+00, 1.39758e+01, -4.9536e+01, -2.37767e+01, 2.00428e+02, -1.73128e+02),
    8: (1.0, -7.45617e-01, 2.44634e+00, -4.27448e+00, 6.21852e+00, -7.00715e+00, 4.72589e+00, -1.3508e+00),
    9: (-7.99008, -1.02207e+00, 2.87904e+00, -6.60847e+00, 1.01685e+01, -9.97783e+00, 5.65782e+00, -1.37835e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8760776B2/embodiment-2")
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
