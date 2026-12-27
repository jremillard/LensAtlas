"""US9864171B2/embodiment-2: miniature camera lens, 5 elements, 5.53 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.53 / 3.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.561, 0.531, (1.544, 55.9)),  # 1
    (69.591, 0.05, None),
    (INF, 0.146, None),  # 3: stop
    (8.128, 0.206, (1.65, 21.4)),
    (2.325, 0.389, None),  # 5
    (6.618, 0.474, (1.639, 23.5)),
    (13.674, 1.008, None),
    (-136.463, 0.593, (1.544, 55.9)),
    (2.896, 0.117, None),
    (57.587, 0.622, (1.639, 23.5)),  # 10
    (-56.425, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.668, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.49398, -2.6303e-03, -1.7802e-02, 9.7941e-03, -1.8875e-02, -1.2358e-02, 0.0, 0.0),
    2: (90.0, -1.0557e-01, 1.9345e-01, -2.2266e-01, 8.1647e-02, 4.5007e-03, -1.0679e-02, 0.0),
    4: (65.393, -2.7564e-01, 9.2805e-01, -1.3296e+00, 1.0055e+00, -3.6223e-01, 4.0832e-02, 0.0),
    5: (0.95932, -2.4168e-01, 9.7502e-01, -1.3454e+00, 1.1442e+00, -4.623e-01, 0.0, 0.0),
    6: (2.5848, -8.3802e-02, 1.2419e-01, 2.9415e-01, -6.6205e-01, 6.133e-01, -2.3488e-01, 0.0),
    7: (60.412, -5.5054e-02, 9.332e-02, 7.4376e-02, -1.1654e-01, 1.302e-01, -6.1417e-02, 0.0),
    8: (66.0, -1.7327e-01, -5.5449e-02, 5.8254e-02, -6.727e-03, -3.2069e-03, 1.4856e-03, -4.8445e-04),
    9: (-0.56778, -1.387e-01, -3.6646e-03, 4.3205e-02, -3.0613e-02, 1.0033e-02, -1.5869e-03, 8.6121e-05),
    10: (-51.597, -1.0051e-01, 9.4299e-02, -4.9552e-02, 1.293e-02, -2.149e-03, 1.8903e-04, -3.5721e-06),
    11: (-84.0, -9.7896e-02, 6.5946e-02, -2.2866e-02, 3.5716e-03, -2.5939e-04, 5.5024e-06, 3.2667e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-2")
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
