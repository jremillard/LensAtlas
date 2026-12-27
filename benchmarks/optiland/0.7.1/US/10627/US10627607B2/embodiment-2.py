"""US10627607B2/embodiment-2: miniature camera lens, 8 elements, 2.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.19 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (500.0, 1.053, (1.58916, 60.62)),  # 1
    (4.357, 3.515, None),
    (-6.774, 1.964, (1.65038, 21.52)),
    (-42.222, 0.156, None),
    (-36.73, 1.422, (1.63493, 23.89)),  # 5
    (-6.683, 0.1, None),
    (2.486, 1.661, (1.58916, 60.62)),
    (17.144, 0.471, None),
    (INF, 0.223, None),  # 9: stop
    (23.514, 0.877, (1.5441, 56.09)),  # 10
    (-1.979, 0.028, None),
    (-1.846, 0.44, (1.65038, 21.52)),
    (375.534, 0.156, None),
    (5.054, 1.129, (1.5348, 55.71)),
    (-3.207, 0.05, None),  # 15
    (3.72, 0.58, (1.5348, 55.71)),
    (1.399, 0.38, None),
    (INF, 0.11, (1.5168, 64.2)),
    (INF, 0.574, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-30.0, 4.8786e-03, -2.4517e-04, 5.9e-06, -7.3405e-08, 4.1641e-10),
    2: (-0.6975, 6.5766e-03, 3.6511e-04, -5.0284e-05, -7.0584e-07, 9.7448e-08),
    3: (-0.1285, 2.1624e-04, 2.2605e-05, 4.2203e-08, 0.0, 0.0),
    4: (-1.5397, 1.403e-04, -5.2969e-06, 0.0, 0.0, 0.0),
    5: (14.8436, 2.544e-04, -3.0704e-06, 0.0, 0.0, 0.0),
    6: (-5.7206, 3.2255e-04, -7.8026e-05, 6.5493e-06, 0.0, 0.0),
    7: (-0.1194, 5.4461e-04, 2.3602e-05, -9.0081e-05, -1.7286e-05, 0.0),
    8: (12.5582, 9.0423e-05, -1.783e-03, 2.8334e-04, 0.0, 0.0),
    10: (8.1239, -1.5054e-02, -6.3236e-03, -9.7193e-03, 1.8799e-02, 0.0),
    11: (0.6759, -3.2989e-02, -8.4955e-03, -3.1898e-02, 2.3033e-02, 0.0),
    12: (1.1075, 8.946e-03, -5.2304e-03, -6.6465e-03, 1.3602e-02, 0.0),
    13: (90.0, -3.0228e-02, 1.5624e-02, -1.4261e-03, -1.5364e-04, 0.0),
    14: (2.743, -2.817e-02, -6.3268e-03, 1.4007e-03, -4.5446e-05, 0.0),
    15: (-40.9818, 1.9091e-02, -1.4042e-02, 1.6022e-03, 1.2142e-05, 0.0),
    16: (0.3716, -8.2607e-02, 3.3974e-03, 1.4428e-03, -1.321e-04, 0.0),
    17: (-6.9169, -3.0383e-02, 2.6738e-03, -1.1613e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627607B2/embodiment-2")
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
