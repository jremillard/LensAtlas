"""US8314999B1/embodiment-2: miniature camera lens, 4 elements, 3.65 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.65 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.144, None),  # 1: stop
    (1.2814, 0.498, (1.544, 55.9)),
    (11.4427, 0.054, None),
    (13.461, 0.471, (1.632, 23.4)),
    (2.97447, 0.737, None),  # 5
    (9.4073, 0.568, (1.53, 55.8)),
    (1.69384, 0.072, None),
    (1.07242, 0.566, (1.53, 55.8)),
    (1.48326, 0.5, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.8009, 1.88836e-01, -1.04125e-01, -8.60084e-02, -1.61981e-01, 6.21719e-01, -9.16013e-01, -2.07307e-01),
    3: (0.0, -3.50249e-01, 2.28463e-01, 2.15337e-02, -2.63185e-01, 2.90649e-02, 5.68586e-03, -6.19937e-01),
    4: (-1.0, -2.99084e-01, 3.77477e-01, -6.0637e-02, 2.1146e-01, -1.06545e-01, -9.99343e-01, 8.38411e-01),
    5: (4.68521, 7.90977e-03, 1.65254e-01, 2.02882e-01, -2.8092e-01, -2.59201e-01, 1.81586e+00, -1.65088e+00),
    6: (-1.0, 4.65319e-02, -4.06928e-01, 4.88437e-01, -3.00572e-01, 3.83779e-02, 4.96911e-03, 0.0),
    7: (-8.80591, -1.12317e-01, 6.98256e-02, -5.18286e-02, 1.84513e-02, -4.07439e-03, 4.09964e-04, 0.0),
    8: (-0.668461, -6.2767e-01, 5.18664e-01, -3.44006e-01, 1.22913e-01, -2.0952e-02, 1.25752e-03, 0.0),
    9: (-0.820325, -3.45406e-01, 2.1704e-01, -1.07206e-01, 2.9137e-02, -4.1253e-03, 2.62729e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8314999B1/embodiment-2")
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
