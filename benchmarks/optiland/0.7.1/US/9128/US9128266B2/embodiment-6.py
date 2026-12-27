"""US9128266B2/embodiment-6: miniature camera lens, 5 elements, 2.87 mm, f/2.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.87 / 2.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.092, None),  # 1: stop
    (1.201, 0.2, (1.544, 55.9)),
    (1.025, 0.086, None),
    (1.699, 0.483, (1.544, 55.9)),
    (-1.524, 0.03, None),  # 5
    (-20.487, 0.322, (1.64, 23.3)),
    (2.276, 0.449, None),
    (-1.081, 0.469, (1.544, 55.9)),
    (-1.307, 0.03, None),
    (1.354, 0.759, (1.535, 55.7)),  # 10
    (1.145, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.167, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.083, 2.4356e-02, -1.9231e-01, -1.1101e+00, 1.8998e+00, -2.0658e+00, 0.0, 0.0),
    3: (-3.1534, 1.0301e-02, -2.1414e-01, -1.0913e+00, 6.4606e-01, -5.8373e-01, 0.0, 0.0),
    4: (-9.9473, 1.4152e-01, -2.0542e-02, -8.4305e-01, 9.8372e-01, 4.8181e-01, -8.9488e-01, 0.0),
    5: (-5.8764, -1.021e-01, -1.7556e+00, 1.4002e+01, -5.4451e+01, 1.1212e+02, -1.1296e+02, 4.3603e+01),
    6: (1.0, -1.8494e-01, 9.322e-02, 2.2743e-01, -1.4717e+00, 2.098e+00, -1.5004e+00, 1.9616e-11),
    7: (-7.0093, -1.1706e-01, 1.4856e-01, -5.1237e-01, 9.8099e-01, -7.8351e-01, 1.9554e-01, 2.4874e-10),
    8: (-11.625, -2.9105e-01, -9.441e-01, 5.9032e+00, -1.7268e+01, 2.9474e+01, -2.497e+01, 8.0482e+00),
    9: (-1.2147, -1.2575e-01, -8.2834e-01, 3.6159e+00, -7.2782e+00, 8.5682e+00, -5.0974e+00, 1.1659e+00),
    10: (-10.184, -3.0937e-01, 8.0404e-02, 1.9724e-01, -2.4653e-01, 1.345e-01, -3.8603e-02, 4.5253e-03),
    11: (-5.359, -9.2889e-02, -3.2109e-02, 6.4139e-02, -4.0264e-02, 1.2846e-02, -2.0893e-03, 1.3046e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9128266B2/embodiment-6")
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
