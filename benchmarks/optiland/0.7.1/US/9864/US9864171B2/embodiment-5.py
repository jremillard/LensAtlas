"""US9864171B2/embodiment-5: miniature camera lens, 5 elements, 5.77 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.77 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.477, None),  # 1: stop
    (1.546, 0.775, (1.544, 55.9)),
    (26.184, 0.172, None),
    (11.517, 0.2, (1.65, 21.4)),
    (3.47, 0.25, None),  # 5
    (32.469, 0.746, (1.639, 23.5)),
    (6.869, 1.064, None),
    (-89.654, 0.461, (1.544, 55.9)),
    (2.888, 0.104, None),
    (8.875, 0.735, (1.639, 23.5)),  # 10
    (-85.981, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.542, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2383, 7.8605e-04, 9.3296e-03, -2.2174e-03, -1.8722e-03, 1.9789e-03, 0.0, 0.0),
    3: (-78.184, -9.1337e-02, 2.2939e-01, -2.2666e-01, 1.0213e-01, -8.6224e-03, -5.1449e-03, 0.0),
    4: (27.294, -2.7447e-01, 9.3004e-01, -1.2585e+00, 9.661e-01, -3.7248e-01, 4.0933e-02, 0.0),
    5: (1.9279, -2.6335e-01, 9.7082e-01, -1.3344e+00, 1.206e+00, -4.6245e-01, 0.0, 0.0),
    6: (-90.0, -9.3068e-02, 9.1462e-02, 2.3971e-01, -5.9908e-01, 6.0951e-01, -2.3452e-01, 0.0),
    7: (38.34, -2.6406e-02, 2.1737e-02, 5.5912e-02, -1.148e-01, 1.1704e-01, -5.2694e-02, -9.836e-04),
    8: (66.0, -1.4579e-01, -6.06e-02, 5.6341e-02, -1.2079e-02, 1.3682e-04, 2.7946e-04, 0.0),
    9: (-0.37296, -1.487e-01, 2.4822e-03, 4.1844e-02, -3.0381e-02, 1.0014e-02, -1.6247e-03, 7.9101e-05),
    10: (-47.132, -9.9835e-02, 9.3684e-02, -4.9017e-02, 1.2874e-02, -2.1059e-03, 2.0096e-04, -2.3469e-05),
    11: (-84.0, -9.4121e-02, 6.2208e-02, -2.239e-02, 3.6874e-03, -2.8247e-04, -3.9217e-06, 1.3525e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-5")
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
