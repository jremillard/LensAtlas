"""US10054767B2/embodiment-2: miniature camera lens, 6 elements, 3.937 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.937 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (5.431932967, 0.8, (1.544, 55.96)),
    (-59.05647381, 0.0, None),
    (INF, 0.187, None),
    (3.652087066, 0.325, (1.642, 22.46)),  # 5
    (2.451151358, 0.271, None),
    (7.566940154, 0.845, (1.544, 55.96)),
    (-11.80094423, 0.329, None),
    (-2.295901061, 0.845, (1.544, 55.96)),
    (-1.119543698, 0.05, None),  # 10
    (10.27776314, 0.375, (1.642, 22.46)),
    (-3.317200075, 0.05, None),
    (7.64432759, 0.4, (1.642, 22.46)),
    (1.018940222, 0.787, None),
    (INF, 0.42, (1.517, 64.13)),  # 15
    (INF, 0.93, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-9.672016, -3.521377e-02, 3.817781e-01, -1.484518e+00, 2.966758e+00, -3.376212e+00, 2.204154e+00, -7.692417e-01, 1.112092e-01),
    3: (-89.99884, -6.990443e-02, 9.589564e-02, -1.55622e-01, 1.388592e-01, -7.145006e-02, 1.87094e-02, -1.935232e-03, 0.0),
    5: (-56.33964, 3.786252e-03, -1.233273e-01, 1.647475e-01, -1.80894e-01, 1.260316e-01, -4.963681e-02, 7.832566e-03, 0.0),
    6: (-4.714524, -6.927918e-02, 5.626954e-02, -7.572008e-02, 6.171903e-02, -3.0311e-02, 7.719855e-03, -7.730803e-04, 0.0),
    7: (15.25891, -2.635941e-02, -3.136161e-02, 5.220172e-02, -5.166506e-02, 2.412782e-02, -5.121586e-03, 4.02904e-04, 0.0),
    8: (-68.40624, -4.599674e-02, 1.279117e-02, -2.129193e-02, 8.602254e-03, -1.766672e-04, -4.439865e-04, 6.166007e-05, 0.0),
    9: (-1.307354, -4.241518e-02, 7.256388e-02, -1.09884e-01, 8.200036e-02, -2.9053e-02, 4.887458e-03, -3.155171e-04, 0.0),
    10: (-1.601042, 4.247898e-03, 2.363136e-02, -5.041524e-02, 3.524922e-02, -1.104615e-02, 1.606093e-03, -8.644267e-05, 0.0),
    11: (-10.98051, -1.129775e-01, 1.336945e-01, -6.380262e-02, 1.689788e-02, -2.89637e-03, 3.055564e-04, -1.466646e-05, 0.0),
    12: (-73.88353, -3.259847e-02, 9.674594e-02, -4.94547e-02, 1.168008e-02, -1.473678e-03, 9.685603e-05, -2.62241e-06, 0.0),
    13: (-87.27475, 1.106529e-01, -6.300834e-02, 1.676739e-02, -2.526489e-03, 2.20109e-04, -1.026023e-05, 1.948524e-07, 0.0),
    14: (-4.45513, 7.14543e-03, -1.060819e-02, 2.418114e-03, -2.295706e-04, 4.82245e-06, 6.066178e-07, -3.061311e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10054767B2/embodiment-2")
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
