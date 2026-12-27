"""US10613297B2/embodiment-7: miniature camera lens, 6 elements, 4.21 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.21 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.321, None),  # 1: stop
    (2.033, 0.713, (1.545, 56.1)),
    (12.947, 0.044, None),
    (INF, 0.015, None),
    (15.219, 0.23, (1.661, 20.3)),  # 5
    (5.579, 0.396, None),
    (18.357, 0.655, (1.661, 20.3)),
    (15.116, 0.246, None),
    (-3.216, 0.715, (1.545, 56.1)),
    (-1.423, 0.051, None),  # 10
    (2.08, 0.35, (1.639, 23.3)),
    (1.509, 0.759, None),
    (5.239, 0.37, (1.544, 56)),
    (1.974, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),  # 15
    (INF, 0.533, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.16091, -2.6329e-03, 6.5044e-03, -1.9315e-02, 1.6565e-02, -8.2976e-03, 0.0, 0.0),
    3: (-84.598, -1.1913e-01, 1.3851e-01, 1.457e-02, -1.7326e-01, 1.2357e-01, -2.7894e-02, 0.0),
    5: (1.9411, -1.7596e-01, 2.9221e-01, -1.2413e-01, -9.8106e-02, 1.0816e-01, -2.6222e-02, 0.0),
    6: (-83.142, -5.0768e-02, 1.2352e-01, -9.0479e-02, 2.3743e-02, -5.6459e-03, 5.169e-03, 0.0),
    7: (-90.0, -1.2084e-01, 1.1022e-01, -3.7832e-01, 6.4916e-01, -6.4524e-01, 3.2792e-01, -6.3588e-02),
    8: (7.1327, -8.4877e-02, 1.1532e-01, -2.0202e-01, 1.9892e-01, -1.1881e-01, 3.9574e-02, -5.324e-03),
    9: (-3.4491, -1.8189e-02, 9.1591e-02, -9.6144e-02, 4.4335e-02, -7.1322e-03, 0.0, 0.0),
    10: (-1.2934, 3.1691e-02, -3.7742e-02, 5.2016e-02, -4.629e-02, 2.4891e-02, -6.3902e-03, 6.0226e-04),
    11: (-0.37513, -9.6183e-02, -4.0838e-03, 9.6722e-03, -5.1785e-03, 1.041e-03, -6.5839e-05, 0.0),
    12: (-1.7546, -1.1832e-01, 3.6697e-02, -9.1016e-03, 1.0315e-03, 6.165e-05, -2.3103e-05, 1.3435e-06),
    13: (-2.0087, -1.405e-01, 1.8557e-02, 4.5278e-03, -1.396e-03, 1.2303e-04, -2.2021e-06, -1.3479e-07),
    14: (-1.723, -1.5708e-01, 5.4579e-02, -1.5502e-02, 3.2497e-03, -4.3007e-04, 3.1103e-05, -9.2655e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10613297B2/embodiment-7")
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
