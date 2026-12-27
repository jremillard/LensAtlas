"""US12287458B2/embodiment-10: camera lens, 5 elements, 10.86 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.86 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.577, None),  # 1: stop
    (2.534, 0.866, (1.544, 56)),
    (13.178, 0.1, None),
    (7.024, 0.448, (1.7, 17)),
    (3.996, 3.619, None),  # 5
    (-8.884, 0.433, (1.566, 37.4)),
    (18.362, 0.571, None),
    (24.895, 1.185, (1.66, 20.4)),
    (-14.497, 0.157, None),
    (-35.476, 0.39, (1.544, 56)),  # 10
    (5.165, 0.3, None),
    (INF, 0.376, (1.517, 64.2)),
    (INF, 0.975, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.0066448, 7.3047e-04, 2.4805e-04, 1.8229e-04, -5.3199e-06, -1.0325e-05, 2.1479e-06, 2.4927e-06, 0.0),
    3: (50.0, 1.3737e-03, 1.5545e-04, -1.305e-04, -4.8379e-06, 3.6663e-06, 6.4699e-06, 9.6708e-07, 0.0),
    4: (6.4509, 6.0413e-03, -1.2545e-03, 2.0749e-03, -1.7926e-03, 7.8806e-04, -1.6757e-04, 1.3512e-05, 0.0),
    5: (3.3592, 7.8762e-03, -1.4492e-03, 2.5852e-03, -1.0255e-03, -2.0333e-05, 1.4435e-04, -2.2984e-05, 0.0),
    6: (15.508, -5.6979e-03, -9.3092e-03, -1.1186e-04, 1.569e-03, -6.2782e-04, 1.0872e-04, -6.8654e-06, 0.0),
    7: (-56.836, -1.5947e-02, 9.1836e-04, -9.0274e-04, 3.0561e-04, -4.7944e-05, 4.7533e-06, -2.2059e-07, 0.0),
    8: (-58.726, -3.4726e-02, 4.522e-03, 3.5787e-03, -1.8354e-03, 3.5462e-04, -3.2059e-05, 1.1233e-06, 0.0),
    9: (4.6193, -9.1248e-03, -1.3475e-02, 7.3945e-03, -1.6079e-03, 1.5372e-04, -3.2134e-06, -4.3518e-07, 2.21e-08),
    10: (0.3022, -5.6009e-02, 2.7212e-02, -9.1863e-03, 1.776e-03, -1.9928e-04, 1.293e-05, -4.4979e-07, 6.4869e-09),
    11: (-71.816, -5.9634e-02, 3.4371e-02, -1.1482e-02, 2.1425e-03, -2.3289e-04, 1.4722e-05, -5.0288e-07, 7.1806e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287458B2/embodiment-10")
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
