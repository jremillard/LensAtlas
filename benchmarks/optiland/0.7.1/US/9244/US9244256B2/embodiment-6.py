"""US9244256B2/embodiment-6: miniature camera lens, 5 elements, 4.35 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.35 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.065, None),  # 1: stop
    (9.018, 0.408, (1.544, 55.9)),
    (-5.969, 0.035, None),
    (1.143, 0.23, (1.639, 23.5)),
    (0.914, 0.458, None),  # 5
    (10.46, 0.64, (1.544, 55.9)),
    (-2.498, 0.5, None),
    (-0.546, 0.287, (1.639, 23.5)),
    (-0.865, 0.035, None),
    (1.361, 0.362, (1.544, 55.9)),  # 10
    (2.518, 0.3, None),
    (INF, 2.7, (1.517, 64.2)),
    (INF, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.354, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (25.87, 9.5545e-02, -1.7616e-01, 2.1283e-01, -2.0101e-01, 9.8741e-02, -2.2261e-02, 0.0),
    3: (4.8204, 1.4182e-01, -2.0205e-01, 1.3056e-01, -6.8246e-02, 1.4479e-02, 0.0, 0.0),
    4: (-6.4281, 1.3338e-01, -3.6812e-01, 4.5435e-01, -4.2653e-01, 2.0843e-01, -3.9124e-02, 0.0),
    5: (-4.5869, 5.1134e-02, -2.7305e-01, 3.4453e-01, -3.5987e-01, 2.0319e-01, -4.2754e-02, 0.0),
    6: (48.449, -1.0557e-01, -3.4867e-02, -1.2199e-02, 2.9654e-03, 3.0703e-02, -1.1543e-02, 0.0),
    7: (1.7098, -7.3412e-02, -1.1828e-02, -1.3773e-02, 5.9809e-02, -3.3021e-02, 6.5079e-03, 0.0),
    8: (-2.8091, -1.8683e-01, 9.4081e-02, 5.2341e-02, -4.8243e-02, 1.8819e-02, -3.5679e-03, 0.0),
    9: (-4.7336, -1.5668e-01, 1.0713e-01, 3.6139e-04, -3.9682e-02, 2.9501e-02, -6.4554e-03, 0.0),
    10: (-1.899, -2.8422e-01, 2.9567e-01, -2.932e-01, 1.773e-01, -5.8069e-02, 9.5161e-03, -6.0414e-04),
    11: (-29.917, 5.5272e-02, -9.8203e-02, 4.3561e-02, -9.5708e-03, 2.6355e-03, -8.9279e-04, 1.1843e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244256B2/embodiment-6")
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
