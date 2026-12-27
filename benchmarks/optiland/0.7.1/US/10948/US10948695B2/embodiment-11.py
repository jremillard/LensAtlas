"""US10948695B2/embodiment-11: miniature camera lens, 7 elements, 4.76 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.76 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.671, None),  # 1: stop
    (1.872, 0.66, (1.545, 56.1)),
    (3.559, 0.035, None),
    (2.276, 0.24, (1.669, 19.5)),
    (1.623, 0.12, None),  # 5
    (2.555, 0.566, (1.544, 56)),
    (10.845, 0.14, None),
    (INF, 0.259, None),
    (100.0, 0.362, (1.669, 19.5)),
    (33.199, 0.329, None),  # 10
    (26.006, 0.33, (1.669, 19.5)),
    (17.886, 0.177, None),
    (5.623, 0.435, (1.669, 19.5)),
    (5.218, 0.212, None),
    (2.764, 0.662, (1.534, 55.9)),  # 15
    (1.881, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.049799, 6.1793e-04, 6.0717e-04, 1.4612e-03, -4.9309e-03, 3.3059e-03, -8.691e-04, 0.0, 0.0),
    3: (2.0541, -8.5288e-02, 2.1129e-01, -2.51e-01, 1.4655e-01, -4.1369e-02, 4.3993e-03, 0.0, 0.0),
    4: (0.12122, -1.9204e-01, 3.0927e-01, -3.4976e-01, 2.1433e-01, -6.5454e-02, 7.9177e-03, 0.0, 0.0),
    5: (-0.14576, -1.6667e-01, 1.7755e-01, -1.6716e-01, 8.1085e-02, -1.4402e-02, -4.9698e-04, 0.0, 0.0),
    6: (0.87261, -4.1824e-02, 5.1487e-02, -5.2223e-02, 3.6101e-02, -1.7631e-02, 5.5898e-03, 0.0, 0.0),
    7: (34.046, -2.2541e-02, 7.4384e-02, -2.0108e-01, 2.7942e-01, -1.89e-01, 5.1629e-02, 0.0, 0.0),
    9: (0.0, -4.7162e-02, -8.0235e-02, 1.799e-01, -2.3675e-01, 1.4612e-01, -3.3725e-02, 0.0, 0.0),
    10: (0.0, -5.6555e-02, 7.7894e-03, -3.5261e-02, 5.0648e-02, -4.6693e-02, 2.3196e-02, -4.1735e-03, 0.0),
    11: (7.9117, -7.3869e-02, 9.1019e-02, -1.3096e-01, 1.0845e-01, -6.0865e-02, 1.7949e-02, -1.9989e-03, 0.0),
    12: (11.612, -3.3645e-02, -6.9595e-02, 1.071e-01, -7.7731e-02, 2.8718e-02, -5.1523e-03, 3.5623e-04, 0.0),
    13: (0.15286, 7.4078e-02, -2.2374e-01, 2.0057e-01, -1.1622e-01, 4.1271e-02, -8.4085e-03, 9.0112e-04, -3.9413e-05),
    14: (-0.017014, 1.4068e-02, -6.8571e-02, 4.4804e-02, -1.9066e-02, 5.129e-03, -8.055e-04, 6.6671e-05, -2.2343e-06),
    15: (-0.92873, -2.4874e-01, 1.113e-01, -3.433e-02, 7.9892e-03, -1.3146e-03, 1.3923e-04, -8.4076e-06, 2.1922e-07),
    16: (-1.0, -2.0004e-01, 9.244e-02, -3.5845e-02, 9.6685e-03, -1.6568e-03, 1.7004e-04, -9.4952e-06, 2.2159e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948695B2/embodiment-11")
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
