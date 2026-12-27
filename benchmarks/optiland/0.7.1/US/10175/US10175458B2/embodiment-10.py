"""US10175458B2/embodiment-10: camera lens, 5 elements, 10.01 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.01 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.815, None),  # 1: stop
    (2.405, 1.903, (1.544, 55.9)),
    (63.407, 0.392, None),
    (-2.187, 0.45, (1.66, 20.4)),
    (-6.232, 0.167, None),  # 5
    (8.814, 0.524, (1.66, 20.4)),
    (10.117, 0.296, None),
    (-3.943, 0.625, (1.66, 20.4)),
    (-3.113, 0.385, None),
    (-24.8, 0.402, (1.544, 55.9)),  # 10
    (15.467, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 3.903, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.32931, -3.3078e-03, 3.922e-04, -5.7668e-04, 1.6076e-04, -2.6087e-05, 0.0),
    3: (-99.0, 2.8751e-02, -7.0779e-03, -2.5533e-03, 1.94e-03, -4.5204e-05, 0.0),
    4: (-15.28, 1.1172e-01, -1.132e-01, 5.0277e-02, -8.2251e-03, -1.0095e-04, 0.0),
    5: (-45.131, 3.2805e-01, -3.8787e-01, 2.7257e-01, -1.3186e-01, 4.8364e-02, -8.6999e-03),
    6: (31.079, 6.8893e-02, -1.8128e-01, 1.462e-01, -7.7637e-02, 3.2177e-02, -5.9694e-03),
    7: (17.379, -3.0538e-02, -2.7964e-02, 6.4881e-02, -4.2528e-02, 1.0035e-02, 0.0),
    8: (-7.721, 6.3352e-02, -1.1809e-01, 2.0898e-01, -1.7572e-01, 6.8465e-02, -1.0228e-02),
    9: (-2.7995, 3.9864e-02, -8.7797e-02, 1.4042e-01, -1.0773e-01, 3.8697e-02, -5.2074e-03),
    10: (89.439, -1.0075e-01, -5.025e-02, 1.1484e-01, -9.0116e-02, 3.0823e-02, -3.7347e-03),
    11: (75.141, -1.0859e-01, 2.1072e-02, 8.5198e-03, -1.1484e-02, 4.0352e-03, -4.9313e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175458B2/embodiment-10")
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
