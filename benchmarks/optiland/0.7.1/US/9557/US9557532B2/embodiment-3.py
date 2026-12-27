"""US9557532B2/embodiment-3: miniature camera lens, 6 elements, 4.14 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.14 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.338, None),  # 1: stop
    (1.413, 0.414, (1.544, 55.9)),
    (2.949, 0.076, None),
    (2.266, 0.24, (1.634, 23.8)),
    (1.46, 0.175, None),  # 5
    (3.615, 0.612, (1.544, 55.9)),
    (-32.0, 0.155, None),
    (3.647, 0.254, (1.544, 55.9)),
    (13.067, 0.544, None),
    (-1.131, 0.313, (1.634, 23.8)),  # 10
    (-1.307, 0.28, None),
    (-28.027, 0.9, (1.535, 55.7)),
    (3.146, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.328, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12126, -1.791e-03, 3.0643e-02, -4.511e-02, 1.1983e-02, 9.3458e-02, -5.8316e-02, 0.0),
    3: (-19.127, -5.0245e-02, 1.8947e-01, -7.1721e-02, 1.7478e-03, 4.0651e-02, -4.9157e-03, 0.0),
    4: (-33.282, -8.6563e-02, 1.2076e-01, 5.6691e-02, -1.572e-01, 6.7092e-02, 5.6853e-03, 0.0),
    5: (-7.669, 1.8064e-02, 9.6196e-02, 1.0864e-01, -2.6994e-01, 1.1786e-01, 5.7352e-02, 0.0),
    6: (-42.371, 5.5124e-02, 2.6276e-03, -1.6239e-02, 2.5068e-02, 1.8781e-03, 0.0, 0.0),
    7: (1.0, -1.6944e-01, 4.2489e-02, -2.2318e-02, -2.7766e-02, 2.444e-02, 0.0, 0.0),
    8: (-45.653, -1.1484e-01, -1.112e-01, -5.6364e-02, -1.7965e-02, 2.2094e-02, 6.8712e-02, -6.0709e-02),
    9: (9.4826, -1.6281e-02, -1.0223e-01, 2.1317e-02, 2.8186e-02, -1.9268e-03, -3.7867e-03, 0.0),
    10: (-2.931, -9.0271e-02, -8.741e-03, 1.1137e-01, -4.781e-02, -3.7282e-03, 1.0021e-03, -4.9109e-04),
    11: (-0.65389, 4.1455e-02, -1.7099e-02, 3.376e-02, 8.7672e-03, -5.6339e-03, -4.0762e-03, 1.4667e-03),
    12: (-4.0353, -1.6111e-01, 9.5554e-02, -6.5222e-02, 3.8474e-02, -1.2281e-02, 1.8974e-03, -1.1305e-04),
    13: (-16.622, -5.6268e-02, 2.4745e-02, -1.2885e-02, 4.4307e-03, -9.1613e-04, 1.0173e-04, -4.6389e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557532B2/embodiment-3")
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
