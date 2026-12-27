"""US9958645B2/embodiment-7: miniature camera lens, 6 elements, 3.89 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.89 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.287, None),  # 1: stop
    (1.519, 0.577, (1.544, 56)),
    (18.369, 0.067, None),
    (INF, 0.23, (1.66, 20.4)),
    (4.615, 0.35, None),  # 5
    (8.218, 0.286, (1.544, 56)),
    (15.013, 0.297, None),
    (-2.378, 0.3, (1.639, 23.5)),
    (-3.041, 0.132, None),
    (2.641, 0.51, (1.544, 56)),  # 10
    (2.379, 0.268, None),
    (1.313, 0.52, (1.544, 56)),
    (1.198, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.453, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.45242, 4.3368e-03, 2.3676e-02, -4.1573e-02, -1.2364e-02, 7.1334e-02, -8.702e-02, 7.2094e-03),
    3: (90.0, -9.2227e-02, 2.5667e-01, -5.8184e-01, 6.9119e-01, -5.8133e-01, 2.2742e-01, -3.0995e-03),
    4: (0.0, -7.5624e-02, 3.2462e-01, -4.3371e-01, 1.6731e-01, 8.8371e-02, -3.1152e-02, 1.2539e-03),
    5: (4.0173, -2.5366e-02, 1.5813e-01, -1.4869e-01, -1.5237e-02, 1.7848e-01, -6.771e-02, -1.6999e-03),
    6: (-73.598, -1.8899e-01, 3.7414e-01, -1.9629e+00, 4.9916e+00, -7.424e+00, 6.0133e+00, -1.9476e+00),
    7: (41.074, -2.1427e-01, 5.8502e-01, -1.9856e+00, 3.5446e+00, -3.7976e+00, 2.3187e+00, -5.7637e-01),
    8: (-7.8475, -1.3188e-01, 3.9837e-01, -6.1468e-01, 3.5177e-01, -5.6586e-03, -3.9122e-02, -2.6498e-03),
    9: (-14.975, -1.1688e-01, 1.4106e-01, -1.3684e-01, 8.8338e-02, -1.3934e-02, -1.0179e-02, 3.2433e-03),
    10: (-0.57154, 8.0268e-03, -1.3906e-01, 1.0429e-01, -5.1139e-02, 1.5352e-02, -2.3573e-03, 1.4007e-04),
    11: (-31.118, 1.0656e-01, -1.2339e-01, 6.1796e-02, -2.0404e-02, 4.22e-03, -5.0451e-04, 2.6888e-05),
    12: (-5.4354, -2.3222e-01, 1.1181e-01, -3.7307e-02, 8.3744e-03, -1.1709e-03, 9.7018e-05, -3.8352e-06),
    13: (-0.95419, -3.6711e-01, 2.0661e-01, -9.2037e-02, 2.5911e-02, -4.2499e-03, 3.708e-04, -1.3265e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958645B2/embodiment-7")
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
