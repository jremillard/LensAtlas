"""US10185125B2/embodiment-4: miniature camera lens, 5 elements, 2.61 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.61 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.225, 0.362, (1.545, 56)),  # 1
    (2.78, 0.057, None),
    (INF, 0.178, None),  # 3: stop
    (-7.303, 0.385, (1.544, 55.9)),
    (-1.547, 0.03, None),  # 5
    (-5.168, 0.23, (1.66, 20.4)),
    (5.166, 0.371, None),
    (-1.717, 0.625, (1.584, 28.2)),
    (-0.509, 0.03, None),
    (4.355, 0.332, (1.639, 23.3)),  # 10
    (0.555, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.2778, -1.0811e-01, 1.2201e-01, -9.7945e-01, 5.0057e-01, 2.0001e+00, -4.9632e+00, 0.0),
    2: (-2.9383, -4.0031e-03, -2.174e-01, 2.8781e-01, -2.3879e+00, 2.039e+00, 0.0, 0.0),
    4: (16.267, -9.682e-02, -3.6494e-01, -8.4946e-01, 6.049e+00, -2.0819e+01, 1.851e+01, 0.0),
    5: (0.62656, -7.9552e-01, 4.8278e+00, -1.7397e+01, 2.8328e+01, -1.9371e+01, 0.0, 0.0),
    6: (23.893, -1.4027e+00, 6.1816e+00, -2.0098e+01, 3.2337e+01, -2.7089e+01, 7.0468e+00, 0.0),
    7: (-60.299, -7.6294e-01, 2.2359e+00, -5.6683e+00, 8.9491e+00, -8.7626e+00, 3.9645e+00, 0.0),
    8: (-0.34945, -4.87e-01, 1.5546e+00, -8.5303e+00, 2.4037e+01, -3.4165e+01, 2.4181e+01, -6.7236e+00),
    9: (-3.8678, -6.5258e-01, 9.7029e-01, -1.4537e+00, 5.5346e-01, 1.3548e+00, -1.4319e+00, 3.9574e-01),
    10: (-11.843, -1.9433e-01, -5.1458e-02, 2.9026e-01, -2.7212e-01, 1.1818e-01, -2.5175e-02, 2.1475e-03),
    11: (-6.0858, -1.6172e-01, 8.7841e-02, -2.7984e-02, 3.6161e-03, 1.0456e-04, -8.291e-05, 7.9189e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185125B2/embodiment-4")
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
