"""US10156697B1/embodiment-1: miniature camera lens, 7 elements, 3.864 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.864 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (2.85, 0.18, (1.76, 29.23)),
    (2.312, 0.102, None),
    (2.925, 0.551, (1.5445, 55.99)),
    (-11.609, 0.03, None),  # 5
    (3.883, 0.218, (1.6713, 19.24)),
    (3.27, 0.419, None),
    (12.6, 0.559, (1.6713, 19.24)),
    (4.627, 0.366, None),
    (-11.531, 1.049, (1.5352, 56.12)),  # 10
    (-1.126, 0.02, None),
    (7.338, 0.585, (1.5352, 56.12)),
    (4.742, 0.2, None),
    (8.05, 0.461, (1.713, 53.94)),
    (1.57, 0.8, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.191, -2.036e-02, -9.5177e-03, 1.0883e-03, 3.8031e-03, -1.5124e-03, -1.8073e-03, 0.0),
    3: (-0.84695, -6.5342e-03, -3.1024e-03, 1.4078e-02, 7.1337e-03, -6.8636e-03, 9.9544e-03, 0.0),
    4: (-5.7736, -1.1459e-02, -9.2556e-03, -1.1409e-02, 3.6107e-03, 9.9071e-03, -6.5223e-03, 0.0),
    5: (115.69, -6.9384e-02, -5.4223e-03, -1.1455e-02, 1.1984e-03, 2.0115e-03, -4.5969e-03, -1.0604e-03),
    6: (0.0, -4.554e-03, 2.6092e-03, 4.3036e-03, -7.9274e-03, -1.9314e-03, 3.0606e-04, 5.0431e-04),
    7: (0.0, -5.6615e-03, 6.5012e-03, 4.7529e-05, -2.2871e-03, -4.367e-03, -2.6413e-04, 3.7395e-04),
    8: (-8.6454, -1.1252e-01, -8.6455e-03, -8.3206e-03, 9.1072e-03, 6.0063e-03, 2.8316e-04, -2.1907e-03),
    9: (8.2063, -7.5468e-02, -5.484e-03, -6.095e-04, -6.4381e-04, 4.0153e-04, 0.0, 0.0),
    10: (28.278, -2.2413e-03, 1.3931e-02, -8.6938e-03, 4.0519e-05, 5.2954e-04, 0.0, 0.0),
    11: (-2.7764, -6.4865e-02, 2.0704e-02, -2.2567e-03, 3.8974e-04, 0.0, 0.0, 0.0),
    12: (7.9981, -2.0847e-02, 1.5864e-03, -5.8707e-06, -5.4794e-05, 0.0, 0.0, 0.0),
    13: (-1.2131, -2.1183e-03, -4.4223e-05, -1.8591e-06, -1.9818e-07, 0.0, 0.0, 0.0),
    14: (0.59508, 6.1965e-04, -2.0812e-04, -7.9275e-06, 2.4074e-06, 0.0, 0.0, 0.0),
    15: (-6.6514, -1.0302e-02, 1.9031e-03, -2.1975e-04, 7.2039e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10156697B1/embodiment-1")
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
