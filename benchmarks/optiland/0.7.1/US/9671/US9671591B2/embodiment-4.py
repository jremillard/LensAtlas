"""US9671591B2/embodiment-4: miniature camera lens, 7 elements, 4.65 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.65 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.263, None),  # 1: stop
    (2.274, 0.522, (1.544, 55.9)),
    (4.46, 0.094, None),
    (11.801, 0.27, (1.639, 23.5)),
    (5.357, 0.103, None),  # 5
    (2.083, 0.334, (1.544, 55.9)),
    (2.338, 0.247, None),
    (7.482, 0.555, (1.544, 55.9)),
    (-3.54, 0.058, None),
    (-11.839, 0.3, (1.583, 30.2)),  # 10
    (5.697, 0.523, None),
    (-40.234, 0.854, (1.544, 55.9)),
    (-1.765, 0.359, None),
    (-17.961, 0.6, (1.544, 55.9)),
    (1.483, 0.6, None),  # 15
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.87323, -1.1734e-02, 1.8456e-02, -1.1939e-02, -6.7191e-03, 1.3577e-02, -5.5323e-03),
    3: (-19.13, -1.0016e-01, 6.9928e-02, -1.7926e-02, -1.0134e-02, 1.4283e-02, -8.0878e-03),
    4: (0.0, -9.1606e-02, 9.0852e-02, -3.6121e-02, -4.029e-03, 9.3199e-03, -5.4479e-03),
    5: (-1.0, -1.7159e-02, 3.3351e-02, -2.573e-02, 4.1753e-03, -2.9051e-03, 1.1446e-03),
    6: (-4.1435, -9.7813e-03, -1.2657e-02, -1.0476e-02, 7.5336e-05, 0.0, 0.0),
    7: (-0.54992, -4.1397e-02, 2.1559e-04, -1.1053e-02, -1.9925e-04, 0.0, 0.0),
    8: (3.0, -2.0861e-02, 1.0443e-04, -1.8913e-03, -1.7405e-03, -2.7526e-04, 4.1054e-04),
    9: (-20.0, 2.8898e-02, -5.3809e-02, 9.7815e-03, 1.3734e-03, 1.5088e-04, 1.8887e-04),
    10: (4.5399, 8.4936e-02, -1.1335e-01, 6.8806e-02, -2.7897e-02, 7.9085e-03, -1.1445e-03),
    11: (-1.0, -9.3921e-04, -2.8576e-02, 2.0885e-02, -7.5004e-03, 1.6263e-03, -1.7572e-04),
    12: (-20.0, 3.1408e-02, -2.8355e-03, -1.6457e-02, 9.985e-03, -3.0831e-03, 3.5973e-04),
    13: (-9.2826, -4.1472e-02, 7.2284e-02, -4.7761e-02, 1.5623e-02, -2.816e-03, 2.1718e-04),
    14: (-1.1322, -6.3851e-02, 2.29e-02, -9.1577e-03, 2.0775e-03, -2.1134e-04, 7.878e-06),
    15: (-6.9816, -3.498e-02, 8.7373e-03, -1.8446e-03, 2.2861e-04, -1.5312e-05, 4.2238e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671591B2/embodiment-4")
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
