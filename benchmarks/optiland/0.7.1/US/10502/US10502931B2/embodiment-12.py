"""US10502931B2/embodiment-12: miniature camera lens, 7 elements, 4.29 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.29 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.342, 0.19, (1.535, 56.3)),  # 1
    (5.485, 0.1, None),
    (INF, 0.1, None),  # 3: stop
    (3.052, 0.344, (1.53, 55.8)),
    (2.727, 0.139, None),  # 5
    (1.735, 0.811, (1.544, 55.9)),
    (112.278, 0.083, None),
    (8.158, 0.276, (1.544, 55.9)),
    (16.325, 0.227, None),
    (-7.275, 0.506, (1.671, 19.5)),  # 10
    (12.517, 0.601, None),
    (4.571, 1.116, (1.544, 55.9)),
    (16.143, 0.198, None),
    (2.315, 0.829, (1.639, 23.2)),
    (1.435, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.17, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-34.934, -3.5225e-02, 2.5192e-02, -1.055e-02, 2.5958e-03, -2.5159e-04, 0.0, 0.0),
    2: (-42.37, -2.4863e-03, 1.158e-03, 9.4716e-03, -3.6718e-03, 0.0, 0.0, 0.0),
    4: (0.73528, -6.7385e-03, -2.9192e-02, 2.9023e-02, -9.9154e-03, 0.0, 0.0, 0.0),
    5: (-0.69568, -9.7509e-02, 1.343e-02, 1.6472e-02, -8.6493e-03, 0.0, 0.0, 0.0),
    6: (-4.0053, -4.6751e-03, -1.1234e-02, 1.776e-02, -5.5933e-03, 0.0, 0.0, 0.0),
    7: (-89.604, -8.1861e-02, 2.7206e-02, 2.0732e-02, -1.3178e-02, 1.6431e-03, 0.0, 0.0),
    8: (-41.192, -1.0654e-01, 1.0782e-01, -3.1327e-02, -1.3996e-02, 1.1117e-02, -1.9637e-03, 0.0),
    9: (-2.5791, -1.3116e-01, 1.7944e-01, -1.0737e-01, 2.6796e-02, -1.828e-03, 0.0, 0.0),
    10: (-89.741, -2.0164e-01, 2.0193e-01, -6.5789e-02, -4.9917e-04, 2.8007e-03, 0.0, 0.0),
    11: (-18.593, -9.3846e-02, 8.6202e-02, -2.3093e-02, 8.1282e-03, -4.6316e-03, 9.7846e-04, 0.0),
    12: (4.6105, 1.6488e-02, -5.1973e-02, 3.1272e-02, -1.1827e-02, 2.2093e-03, -6.0635e-05, -3.5267e-05),
    13: (-5.3713, 6.6033e-02, -3.8992e-02, 1.2473e-02, -2.975e-03, 5.1948e-04, -5.7128e-05, 2.5156e-06),
    14: (-9.9286, -1.2394e-02, -1.8225e-02, 1.6521e-02, -7.4591e-03, 1.8078e-03, -2.2392e-04, 1.0955e-05),
    15: (-4.7064, -3.9236e-02, 1.254e-02, -3.1722e-03, 5.2704e-04, -5.8765e-05, 3.7041e-06, -9.4344e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502931B2/embodiment-12")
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
