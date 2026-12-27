"""US11215798B2/embodiment-10: miniature camera lens, 6 elements, 3.87 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.87 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.278, 0.974, (1.545, 56.1)),
    (-2.886, 0.079, None),
    (INF, -0.028, None),
    (-20.614, 0.257, (1.669, 19.5)),  # 5
    (3.877, 0.244, None),
    (3.148, 0.241, (1.584, 28.2)),
    (2.664, 0.378, None),
    (-2.58, 0.356, (1.669, 19.5)),
    (-2.652, 0.041, None),  # 10
    (1.591, 0.373, (1.544, 56)),
    (2.471, 0.409, None),
    (3.314, 0.34, (1.534, 55.9)),
    (1.278, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.454, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-10.497, 5.4899e-02, -1.3923e-02, -3.5338e-01, 9.4858e-01, -1.3966e+00, 1.0724e+00, -3.3953e-01, 0.0, 0.0),
    3: (-61.365, -3.7865e-02, -4.4128e-01, 4.5018e-01, 1.0603e+00, -3.164e+00, 3.092e+00, -1.0914e+00, 0.0, 0.0),
    5: (-45.286, 4.5588e-01, -1.3834e+00, 2.6274e+00, -3.0128e+00, 2.0125e+00, -5.7946e-01, 0.0, 0.0, 0.0),
    6: (-3.6982, 1.9834e-01, -2.2645e-01, 2.1441e-01, -1.5057e-01, 1.0836e-01, -1.6953e-02, 0.0, 0.0, 0.0),
    7: (2.9089, -2.6575e-01, -9.6969e-02, 8.3135e-01, -1.4111e+00, 1.0988e+00, -3.2153e-01, 0.0, 0.0, 0.0),
    8: (-3.9355, -1.2353e-01, -3.8233e-01, 1.0712e+00, -1.4391e+00, 1.0345e+00, -3.4575e-01, 4.1334e-02, 0.0, 0.0),
    9: (-1.3656, 5.8007e-01, -1.0727e+00, 1.0925e+00, -5.5497e-01, -8.0327e-02, 1.802e-01, -4.4207e-02, 0.0, 0.0),
    10: (-4.1862, 3.9948e-01, -7.085e-01, 6.4357e-01, -2.6033e-01, -6.6144e-02, 9.9468e-02, -3.0673e-02, 2.8446e-03, 0.0),
    11: (-0.87086, -2.317e-01, 2.3911e-01, -3.8765e-01, 3.6662e-01, -1.9585e-01, 5.2623e-02, -3.7941e-03, -1.0112e-03, 1.5646e-04),
    12: (-43.404, 1.7841e-03, -6.044e-03, -7.3126e-02, 8.2995e-02, -4.1545e-02, 1.145e-02, -1.7983e-03, 1.5142e-04, -5.3587e-06),
    13: (0.57361, -4.0063e-01, 1.5069e-01, -5.0148e-03, -9.7713e-04, -7.2214e-03, 4.0566e-03, -9.4247e-04, 1.0521e-04, -4.6672e-06),
    14: (-1.027, -4.3556e-01, 3.0396e-01, -1.7108e-01, 7.3393e-02, -2.23e-02, 4.4878e-03, -5.6251e-04, 3.967e-05, -1.2011e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215798B2/embodiment-10")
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
