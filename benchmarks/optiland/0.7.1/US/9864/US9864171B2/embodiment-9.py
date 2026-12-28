"""US9864171B2/embodiment-9: miniature camera lens, 5 elements, 7.01 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.01 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (1.555, 0.789, (1.544, 55.9)),
    (16.915, 0.208, None),
    (7.313, 0.22, (1.639, 23.5)),
    (2.179, 0.464, None),  # 5
    (7.17, 0.23, (1.639, 23.5)),
    (6.611, 1.855, None),
    (-5.487, 0.32, (1.544, 55.9)),
    (4.448, 0.091, None),
    (31.984, 0.883, (1.639, 23.5)),  # 10
    (-12.517, -0.4, None),
    (INF, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.428, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.14505, 1.0057e-03, 1.3293e-03, 1.9414e-02, -2.0869e-02, 8.6279e-03, 0.0, 0.0),
    3: (-1.5591, -7.5259e-02, 2.1763e-01, -2.263e-01, 1.0109e-01, 2.7943e-03, -1.1162e-02, 0.0),
    4: (-89.991, -2.6728e-01, 8.9889e-01, -1.3002e+00, 1.0224e+00, -3.8948e-01, 4.1849e-02, 0.0),
    5: (-3.4393, -2.354e-01, 9.8049e-01, -1.4542e+00, 1.2723e+00, -4.4744e-01, 0.0, 0.0),
    6: (29.914, -6.4862e-02, 8.3463e-02, 3.342e-01, -6.9283e-01, 5.742e-01, -1.8443e-01, 0.0),
    7: (26.868, -1.7814e-02, 1.1639e-01, 3.721e-02, -1.4604e-01, 1.5013e-01, -6.3372e-02, 0.0),
    8: (9.4431, -1.1809e-01, -3.3298e-02, 4.9156e-02, -9.4334e-03, -3.9641e-03, 1.2648e-03, 1.1372e-05),
    9: (0.92574, -1.342e-01, 4.6429e-03, 4.3306e-02, -3.0865e-02, 9.9429e-03, -1.5905e-03, 1.018e-04),
    10: (0.058963, -8.4193e-02, 9.3786e-02, -4.8263e-02, 1.3421e-02, -2.097e-03, 1.7473e-04, -6.0765e-06),
    11: (-89.999, -1.0384e-01, 6.9974e-02, -2.2543e-02, 3.6343e-03, -2.6902e-04, 5.1791e-06, 2.0026e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-9")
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
