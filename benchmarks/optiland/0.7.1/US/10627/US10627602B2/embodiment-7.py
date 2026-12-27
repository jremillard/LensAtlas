"""US10627602B2/embodiment-7: miniature camera lens, 6 elements, 4.24 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.313, None),  # 1: stop
    (1.642, 0.56, (1.544, 55.9)),
    (4.107, 0.068, None),
    (2.559, 0.248, (1.66, 20.4)),
    (1.923, 0.395, None),  # 5
    (10.839, 0.699, (1.544, 55.9)),
    (-10.553, 0.528, None),
    (-4.362, 0.322, (1.639, 23.5)),
    (-3.38, 0.05, None),
    (2.488, 0.35, (1.544, 55.9)),  # 10
    (2.52, 0.404, None),
    (3.964, 0.392, (1.735, 16.4)),
    (1.846, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.425, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.41776, 1.2618e-02, 1.0304e-02, -7.9305e-03, 1.1284e-02, -6.4659e-03, 1.9194e-03, 0.0),
    3: (-67.99, -7.7585e-02, 1.5942e-01, -1.1697e-01, 1.6777e-02, 2.9706e-02, -1.4487e-02, 0.0),
    4: (-6.8105, -2.2151e-01, 3.5754e-01, -2.6537e-01, 7.5224e-02, 2.8089e-02, -1.9802e-02, 0.0),
    5: (-1.0373, -1.0143e-01, 1.542e-01, -2.4209e-02, -6.5314e-02, 6.529e-02, -1.237e-02, 0.0),
    6: (45.35, -4.7039e-02, -3.6627e-02, 1.3453e-01, -3.4055e-01, 4.3859e-01, -2.9766e-01, 8.4669e-02),
    7: (51.524, -3.1176e-02, -4.3231e-02, 7.9576e-02, -1.4792e-01, 1.3954e-01, -6.8973e-02, 1.4277e-02),
    8: (-63.008, -8.2637e-02, 9.1966e-02, -1.0074e-01, 6.4058e-02, -2.8343e-02, 5.4179e-03, -8.9431e-05),
    9: (-11.534, -1.3804e-01, 1.3609e-01, -7.8838e-02, 2.9297e-02, -5.7972e-03, 4.5233e-04, 0.0),
    10: (-1.4554, -1.2746e-01, 1.7879e-02, -3.421e-02, 2.6613e-02, -7.9183e-03, 1.0621e-03, -5.4496e-05),
    11: (-2.2223, 1.2203e-02, -9.5863e-02, 6.1754e-02, -2.1573e-02, 4.1576e-03, -4.0463e-04, 1.5349e-05),
    12: (-11.426, -2.6209e-01, 1.7925e-01, -7.2076e-02, 1.7045e-02, -2.3152e-03, 1.679e-04, -5.0463e-06),
    13: (-10.83, -1.4318e-01, 7.5055e-02, -2.8229e-02, 7.0062e-03, -1.0588e-03, 8.662e-05, -2.9046e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627602B2/embodiment-7")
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
