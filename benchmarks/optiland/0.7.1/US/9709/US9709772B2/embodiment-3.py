"""US9709772B2/embodiment-3: miniature camera lens, 3 elements, 2.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 3000.0
STOP = 1
EPD = 2.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05562, None),  # 1: stop
    (1.94827, 1.04553, (1.544, 56.09)),
    (-2.77382, 0.44058, None),
    (-0.48591, 0.22683, (1.642, 22.46)),
    (-0.86286, 0.025, None),  # 5
    (1.28374, 1.25802, (1.544, 56.09)),
    (3.2206, 0.14841, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.5320008, -3.794593e-02, -1.000084e-01, 2.538634e-01, -5.603208e-01, 3.047353e-01, 0.0, 0.0, 0.0, 0.0),
    3: (-21.01338, -2.814876e-01, 3.104407e-01, -1.947994e+00, 6.743885e+00, -1.253974e+01, 1.348572e+01, -8.451553e+00, 2.861288e+00, -4.028677e-01),
    4: (-1.698864, 1.16352e+00, -6.985543e+00, 2.599786e+01, -5.536522e+01, 7.308179e+01, -6.141638e+01, 3.220641e+01, -9.648076e+00, 1.261637e+00),
    5: (-3.307848, 9.972548e-02, -8.875827e-01, 2.20803e+00, 3.494286e+00, -1.92667e+01, 3.231738e+01, -2.855493e+01, 1.354546e+01, -2.731459e+00),
    6: (-0.881253, -9.218401e-01, 2.344987e+00, -6.55307e+00, 1.461331e+01, -2.299762e+01, 2.409654e+01, -1.594975e+01, 6.029039e+00, -9.938363e-01),
    7: (-6.25292, -5.377781e-02, 6.903268e-02, -2.007965e-01, 2.644627e-01, -1.946507e-01, 8.578779e-02, -2.258594e-02, 3.280813e-03, -2.027371e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9709772B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
