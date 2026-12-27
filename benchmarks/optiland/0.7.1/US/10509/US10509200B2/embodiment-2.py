"""US10509200B2/embodiment-2: miniature camera lens, 5 elements, 3.63 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.63 / 1.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.308, None),  # 1: stop
    (1.609, 0.602, (1.545, 56)),
    (6.633, 0.089, None),
    (16.584, 0.238, (1.661, 20.3)),
    (4.26, 0.319, None),  # 5
    (4.211, 0.381, (1.544, 56)),
    (8.497, 0.469, None),
    (85.666, 0.587, (1.544, 56)),
    (-1.492, 0.291, None),
    (-4.987, 0.429, (1.544, 56)),  # 10
    (1.507, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.362, None),
    (-23.948, -0.018347, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15051, 5.9503e-03, -3.6034e-02, 1.4283e-01, -3.4991e-01, 3.5661e-01, -1.4064e-01, 0.0),
    3: (8.9108, -1.5746e-01, 1.4805e-01, -8.6791e-02, 3.855e-02, -4.7985e-02, 1.3146e-02, 0.0),
    4: (90.0, -2.6017e-01, 5.605e-01, -5.0162e-01, 2.2136e-01, -3.8581e-02, 0.0, 0.0),
    5: (-14.697, -1.2868e-01, 4.275e-01, -3.0089e-01, 8.5946e-02, -2.3237e-03, 0.0, 0.0),
    6: (-1.3923, -1.6797e-01, -7.2832e-02, 5.6635e-01, -1.0663e+00, 9.2201e-01, -2.9634e-01, 0.0),
    7: (33.069, -1.1654e-01, -1.8535e-01, 4.7463e-01, -6.043e-01, 3.7446e-01, -8.3484e-02, 0.0),
    8: (-99.0, 7.3317e-02, -1.7097e-01, 6.4352e-02, 5.6812e-02, -8.5982e-02, 3.8716e-02, -5.8099e-03),
    9: (-5.9206, 5.5391e-02, -1.3173e-01, 8.3581e-02, -1.9263e-02, 3.5472e-04, 4.9971e-04, -5.7696e-05),
    10: (2.7243, -1.4263e-01, -7.2846e-03, 5.6243e-02, -2.4267e-02, 4.7191e-03, -4.5225e-04, 1.7423e-05),
    11: (-9.8219, -1.1479e-01, 5.8933e-02, -2.0092e-02, 4.2718e-03, -5.8384e-04, 4.7571e-05, -1.7052e-06),
    14: (-99.0, 1.9569e-03, -6.252e-05, -1.2374e-05, 7.6107e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10509200B2/embodiment-2")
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
