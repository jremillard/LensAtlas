"""US10509202B2/embodiment-5: wide-angle lens, 6 elements, 1.25 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.25 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.437, 0.858, (1.545, 56.1)),  # 1
    (3.657, 0.247, None),
    (1.338, 0.719, (1.511, 56.8)),
    (0.747, 1.885, None),
    (-37.192, 0.662, (1.66, 20.4)),  # 5
    (-4.654, 0.822, None),
    (-3.132, 1.418, (1.544, 56)),
    (-2.202, 0.991, None),
    (INF, 0.04, None),  # 9: stop
    (4.234, 0.716, (1.544, 56)),  # 10
    (-4.132, 1.038, None),
    (6.549, 1.164, (1.614, 26)),
    (-2.847, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.342, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.7021, 9.3345e-03, -1.1834e-03, 5.1163e-05, -7.1524e-07, 0.0, 0.0),
    2: (-0.55225, 3.4379e-03, -3.2881e-03, 4.8069e-04, -2.0053e-05, 0.0, 0.0),
    3: (-2.4199, 7.0338e-02, -3.6609e-02, 7.5107e-03, -7.6067e-04, 3.6789e-05, -6.7499e-07),
    4: (-1.1885, 3.3369e-02, 1.9735e-02, -2.9345e-02, 9.9926e-03, -1.4447e-03, 7.6806e-05),
    5: (-90.0, 1.3169e-02, 2.855e-02, -1.8106e-02, 5.4357e-03, -8.1746e-04, 4.6647e-05),
    6: (-7.5672, 3.1957e-02, 9.3252e-03, -1.3476e-02, 6.352e-03, -1.3513e-03, 1.0382e-04),
    7: (-0.15111, 7.324e-03, -2.0946e-02, 1.6614e-02, -6.3853e-03, 1.2461e-03, -9.4404e-05),
    8: (-2.5662, -5.4404e-03, -5.2091e-03, 1.1525e-02, -8.3912e-03, 2.8242e-03, -3.3939e-04),
    10: (3.5865, 2.3752e-02, -4.6959e-04, -2.6291e-04, 9.6415e-03, -1.673e-03, 0.0),
    11: (-10.041, -4.8428e-03, 9.3178e-03, 4.4593e-03, 3.1751e-03, -2.8262e-03, 0.0),
    12: (10.088, 6.0622e-02, -1.8706e-01, 1.8586e-01, -1.0876e-01, 3.6303e-02, -5.9797e-03),
    13: (-0.5935, 4.7408e-01, -4.9905e-01, 2.6524e-01, -7.8227e-02, 1.1578e-02, -6.7468e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10509202B2/embodiment-5")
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
