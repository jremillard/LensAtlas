"""US10073249B2/embodiment-4: miniature camera lens, 6 elements, 3.67 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.67 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.065, None),  # 1: stop
    (2.991, 0.237, (1.64, 23.3)),
    (2.196, 0.148, None),
    (1.851, 0.734, (1.544, 55.9)),
    (8.75, 0.156, None),  # 5
    (2.009, 0.243, (1.64, 23.3)),
    (2.103, 0.535, None),
    (-21.681, 0.531, (1.544, 55.9)),
    (-2.984, 0.221, None),
    (-3.244, 0.531, (1.64, 23.3)),  # 10
    (-1.151, 0.04, None),
    (-23.523, 0.668, (1.64, 23.3)),
    (1.093, 0.65, None),
    (INF, 0.195, (1.517, 64.2)),
    (INF, 0.307, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-15.571, -3.2894e-02, -1.2159e-02, -3.5751e-03, 2.0298e-02, -9.8714e-03, 0.0, 0.0),
    3: (-8.8676, -7.0871e-02, -2.4757e-03, -2.6541e-03, 2.9736e-02, -1.4663e-02, 0.0, 0.0),
    4: (-2.1774, -1.8274e-02, 1.4458e-02, -1.63e-02, 1.4206e-02, -4.9917e-03, -6.0811e-04, 0.0),
    5: (16.856, -1.1359e-01, 7.0108e-02, -8.1089e-02, 2.5426e-02, 4.6948e-03, -3.2431e-03, 0.0),
    6: (-1.6304, -1.9574e-01, -1.2947e-02, -4.6044e-02, 4.1365e-02, -4.9885e-03, -1.8372e-04, 0.0),
    7: (-2.68, -8.4041e-02, -7.3574e-02, 2.2372e-02, 3.7107e-02, -2.764e-02, 5.81e-03, 0.0),
    8: (-1.8516, -1.6245e-03, -2.3105e-02, 2.1309e-02, -2.4479e-02, 1.7141e-03, 6.6992e-03, -1.7339e-03),
    9: (2.9239, -6.8169e-03, -2.1858e-02, 1.8809e-02, -1.5772e-02, 3.2684e-03, 1.6578e-03, 0.0),
    10: (-17.332, -5.7791e-02, 8.2516e-03, 3.6085e-02, -4.9758e-02, 2.6013e-02, -5.035e-03, -2.2847e-05),
    11: (-4.4222, -7.7226e-02, 9.0074e-02, -4.7181e-02, 2.095e-02, -5.645e-03, 6.0496e-04, -8.1459e-06),
    12: (-30.0, -1.8128e-01, 1.2762e-01, -7.0908e-02, 2.7429e-02, -5.8259e-03, 6.4066e-04, -3.6862e-05),
    13: (-6.029, -9.341e-02, 5.1871e-02, -2.1111e-02, 5.4852e-03, -8.7507e-04, 7.7285e-05, -2.8685e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-4")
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
