"""US8284291B2/embodiment-4: miniature camera lens, 5 elements, 3.9 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.42677, 0.512, (1.544, 55.9)),
    (-69.75549, 0.08, None),
    (-52.41625, 0.29, (1.634, 23.8)),
    (4.02472, 0.445, None),  # 5
    (-3.89004, 0.303, (1.634, 23.8)),
    (-8.87532, 0.214, None),
    (-3.53317, 0.85, (1.544, 55.9)),
    (-0.87684, 0.349, None),
    (-2.37655, 0.409, (1.544, 55.9)),  # 10
    (1.76269, 0.6, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.435, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.03406, 2.52719e-01, -2.95462e-01, 3.63663e-01, -4.12187e-01, 1.88902e-02, -1.58579e-02),
    3: (-1.0, -5.41881e-02, -1.20016e-02, -2.02046e-01, 1.70261e-01, -3.24745e-01, 1.07361e-01),
    4: (-1.0, 2.06788e-02, 2.1107e-02, 1.94998e-01, -9.40797e-01, 1.42254e+00, -7.1628e-01),
    5: (2.64437, 5.7913e-02, 8.38295e-02, 5.73653e-02, -2.19256e-01, 4.47389e-01, -1.67673e-01),
    6: (-31.6098, -2.80465e-01, -1.79698e-01, 4.14579e-01, -4.33381e-01, 2.87655e-01, 0.0),
    7: (20.7188, -1.21604e-01, -1.248e-01, 1.82554e-01, -4.58307e-02, 9.67362e-03, 0.0),
    8: (5.05796, -2.20965e-02, 8.13053e-02, -2.2295e-01, 2.95345e-01, -1.70631e-01, 3.68023e-02),
    9: (-3.00763, -1.48137e-01, 1.55132e-01, -1.27533e-01, 6.6354e-02, -1.65314e-02, 1.27449e-03),
    10: (-8.13548, -5.53829e-03, -2.89847e-02, 1.18443e-02, -8.06426e-04, -1.85387e-04, 2.24795e-05),
    11: (-14.8294, -5.87746e-02, 1.66696e-02, -6.50097e-03, 1.65245e-03, -2.31931e-04, 1.42507e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8284291B2/embodiment-4")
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
