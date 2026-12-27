"""US10606035B2/embodiment-1: miniature camera lens, 7 elements, 4.36 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.36 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-33.63, 0.24, (1.614, 26)),  # 1
    (73.79, 0.454, None),
    (INF, -0.401, None),  # 3: stop
    (1.987, 0.812, (1.544, 56)),
    (-22.27, 0.05, None),  # 5
    (146.754, 0.286, (1.614, 26)),
    (5.983, 0.42, None),
    (12.57, 0.431, (1.65, 21.5)),
    (7.939, 0.265, None),
    (-3.576, 0.757, (1.544, 56)),  # 10
    (-1.452, 0.05, None),
    (3.349, 0.35, (1.639, 23.5)),
    (2.242, 0.733, None),
    (6.228, 0.37, (1.544, 56)),
    (1.838, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.328, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (13.483, -3.7828e-03, -1.5998e-02, 2.688e-02, -1.4272e-02, 3.5159e-03, -3.7281e-04, 0.0),
    2: (56.949, -3.7066e-02, 2.4347e-02, 8.7162e-03, -9.9692e-03, 3.831e-03, -6.7041e-04, 0.0),
    4: (-0.29566, -4.1674e-02, 3.6732e-02, -2.3112e-02, 9.1558e-03, -1.6636e-03, 0.0, 0.0),
    5: (-1.0, -1.0459e-01, 8.1805e-02, 1.0052e-02, -6.267e-02, 4.0853e-02, -8.6984e-03, 0.0),
    6: (-90.0, -1.179e-01, 1.7205e-01, -4.9012e-02, -5.6396e-02, 4.9735e-02, -1.123e-02, 0.0),
    7: (-75.095, -1.9239e-02, 8.3617e-02, -8.3411e-02, 6.0572e-02, -4.3838e-02, 1.4752e-02, 0.0),
    8: (-80.848, -1.564e-01, 1.6286e-01, -4.5355e-01, 7.1451e-01, -6.4976e-01, 3.0088e-01, -5.2769e-02),
    9: (-17.616, -1.1679e-01, 1.1778e-01, -2.1121e-01, 2.3045e-01, -1.4895e-01, 5.373e-02, -7.8451e-03),
    10: (-4.3378, -4.0101e-02, 8.8954e-02, -1.1389e-01, 6.2652e-02, -1.1347e-02, 0.0, 0.0),
    11: (-1.0924, 4.4007e-02, -5.2955e-02, 5.6194e-02, -4.4095e-02, 1.9102e-02, -3.3225e-03, 1.2685e-04),
    12: (1.017, -5.2206e-02, -2.2722e-02, 2.1008e-02, -1.1658e-02, 2.8249e-03, -2.3423e-04, 0.0),
    13: (-1.1621, -9.541e-02, 1.9234e-02, -4.9241e-04, -2.612e-03, 1.003e-03, -1.4591e-04, 7.633e-06),
    14: (-2.2775, -1.4295e-01, 2.4666e-03, 1.8582e-02, -6.3756e-03, 9.9766e-04, -7.832e-05, 2.5034e-06),
    15: (-0.9873, -1.7644e-01, 5.92e-02, -1.6343e-02, 3.2704e-03, -4.0929e-04, 2.7669e-05, -7.6699e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606035B2/embodiment-1")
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
