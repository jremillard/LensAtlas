"""US10890738B2/embodiment-8: miniature camera lens, 5 elements, 5.93 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.93 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.536, None),  # 1: stop
    (1.585, 0.787, (1.545, 56.1)),
    (34.441, 0.261, None),
    (11.747, 0.22, (1.669, 19.5)),
    (3.223, 0.282, None),  # 5
    (INF, 0.01, None),
    (-5.827, 0.23, (1.614, 26)),
    (-24.297, 1.025, None),
    (-10.319, 0.478, (1.669, 19.5)),
    (-4.358, 0.526, None),  # 10
    (-5.62, 0.3, (1.544, 56)),
    (7.915, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.659, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30513, 9.0182e-03, 4.4177e-03, 1.4481e-03, -3.0733e-03, 2.3379e-03, 0.0, 0.0),
    3: (-83.492, 3.53e-02, -2.3502e-02, 6.7623e-03, 1.1006e-02, -5.9727e-03, 0.0, 0.0),
    4: (90.0, 3.8886e-02, -1.7032e-03, -9.5662e-02, 3.6821e-01, -3.9092e-01, 1.2314e-01, 0.0),
    5: (-2.775, 4.0179e-02, 8.7337e-02, -2.1392e-01, 8.7175e-01, -6.2948e-01, 0.0, 0.0),
    7: (-88.916, 4.7016e-02, 1.7642e-01, -1.7024e-01, 4.7107e-01, -4.3099e-01, 8.3509e-02, 0.0),
    8: (-44.543, 1.5337e-01, 1.1634e-01, -9.3461e-02, 6.3407e-02, 5.2193e-02, -8.598e-02, 0.0),
    9: (12.103, 2.766e-02, -2.7222e-02, 2.6134e-02, -1.0248e-02, 1.7265e-04, 8.6035e-04, -1.5668e-04),
    10: (-41.255, -4.2356e-02, 4.9978e-03, 1.3179e-02, -3.3012e-03, -1.7299e-03, 8.744e-04, -1.075e-04),
    11: (-0.19324, -1.8482e-01, 2.9587e-03, 8.6839e-02, -5.4176e-02, 1.5616e-02, -2.2239e-03, 1.2502e-04),
    12: (2.5261, -1.9194e-01, 7.6628e-02, -1.1449e-02, -2.7637e-03, 1.5667e-03, -2.9536e-04, 2.2454e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10890738B2/embodiment-8")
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
