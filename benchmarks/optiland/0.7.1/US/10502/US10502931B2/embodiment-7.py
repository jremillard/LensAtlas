"""US10502931B2/embodiment-7: miniature camera lens, 7 elements, 3.93 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.93 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.121, 0.454, (1.639, 23.2)),  # 1
    (-4.919, 0.05, None),
    (2.009, 0.443, (1.544, 55.9)),
    (2.294, 0.318, None),
    (INF, 0.121, None),  # 5: stop
    (2.463, 0.712, (1.544, 55.9)),
    (-5.977, 0.05, None),
    (55.728, 0.444, (1.671, 19.5)),
    (3.289, 0.364, None),
    (5.73, 0.449, (1.511, 56.8)),  # 10
    (7.93, 0.275, None),
    (-6.925, 0.668, (1.544, 55.9)),
    (-1.265, 0.271, None),
    (12.166, 0.451, (1.534, 55.9)),
    (1.129, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-34.932, -1.4829e-03, 2.6026e-03, -4.2301e-04, 4.0904e-05, 0.0, 0.0, 0.0),
    2: (-42.229, -4.1333e-03, 4.3582e-03, -1.0768e-03, 1.3236e-04, 0.0, 0.0, 0.0),
    3: (-1.2659, -6.511e-02, 2.1164e-02, -1.6518e-02, 3.7607e-03, 0.0, 0.0, 0.0),
    4: (-1.0602, -9.9337e-02, 2.2378e-02, -1.3467e-02, 4.3572e-03, 0.0, 0.0, 0.0),
    6: (-6.8367, 1.1449e-02, -2.9721e-02, 2.3685e-03, 5.3958e-04, 0.0, 0.0, 0.0),
    7: (-90.0, -2.4295e-03, -1.0599e-01, 8.9346e-02, -3.5575e-02, 5.1224e-03, 0.0, 0.0),
    8: (-27.82, 6.6588e-02, -1.2652e-01, 1.1508e-01, -5.1208e-02, 1.0236e-02, -5.7273e-04, 0.0),
    9: (3.4383, -1.9716e-02, 7.4464e-03, -1.4737e-02, 1.0061e-02, -2.7274e-03, 0.0, 0.0),
    10: (-89.992, -4.2053e-02, -2.4744e-02, 4.8701e-03, 1.9636e-02, -6.6914e-03, 0.0, 0.0),
    11: (-18.543, -4.6387e-02, -1.6792e-02, -2.6146e-02, 4.3531e-02, -1.5457e-02, 1.5506e-03, 0.0),
    12: (11.565, 4.8332e-02, 7.1987e-03, -1.3e-01, 1.4043e-01, -6.484e-02, 1.3905e-02, -1.117e-03),
    13: (-5.4318, -3.2788e-02, 4.8089e-02, -8.4033e-02, 6.7015e-02, -2.4838e-02, 3.8886e-03, -1.4595e-04),
    14: (5.2683, -6.7773e-02, -7.4459e-02, 7.423e-02, -2.8597e-02, 4.9408e-03, -2.7267e-04, -8.2399e-06),
    15: (-4.6409, -8.5343e-02, 3.1162e-02, -7.9319e-03, 1.31e-03, -1.5997e-04, 1.2962e-05, -4.8958e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502931B2/embodiment-7")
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
