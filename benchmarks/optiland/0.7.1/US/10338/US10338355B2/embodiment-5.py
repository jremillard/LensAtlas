"""US10338355B2/embodiment-5: miniature camera lens, 6 elements, 3.59 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.59 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.234, None),  # 1: stop
    (1.483, 0.25, (1.566, 30.2)),
    (1.17, 0.05, None),
    (1.352, 0.495, (1.536, 56.1)),
    (9.745, 0.282, None),  # 5
    (-16.605, 0.629, (1.536, 56.1)),
    (-3.813, 0.198, None),
    (-1.03, 0.354, (1.634, 20.4)),
    (-2.674, 0.05, None),
    (1.765, 0.615, (1.634, 20.4)),  # 10
    (-17.351, 0.495, None),
    (8.584, 0.482, (1.584, 28.5)),
    (1.63, 0.492, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.198, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.74286, -1.1995e-01, 2.0237e-01, -4.4043e-01, 4.1968e-01, -2.3376e-01, 0.0, 0.0),
    3: (-3.0163, -1.4732e-01, 7.9815e-01, -1.6839e+00, 1.9935e+00, -1.0599e+00, 0.0, 0.0),
    4: (-1.4303, -2.3673e-01, 6.7309e-01, -1.2528e+00, 1.4204e+00, -5.9898e-01, 0.0, 0.0),
    5: (25.551, -8.4418e-02, -1.1305e-01, 2.5971e-01, -1.8064e-01, -3.2046e-01, 5.7104e-01, 0.0),
    6: (0.0, -1.5607e-01, -8.6954e-02, 1.8492e-02, -4.9949e-02, -7.8841e-02, 1.3066e-01, 0.0),
    7: (0.68939, -1.501e-01, -4.7236e-02, -1.3634e-01, 1.6475e-01, -5.2127e-02, 1.1013e-02, 0.0),
    8: (-4.508, -2.2875e-01, -2.0282e-02, 4.1416e-01, -7.0335e-01, 5.4232e-01, -1.4342e-01, 0.0),
    9: (0.13404, -2.5906e-01, 2.6912e-01, -1.8711e-02, -1.1065e-01, 6.5826e-02, -9.9187e-03, 0.0),
    10: (-13.391, -5.8644e-02, -1.4529e-02, 3.0441e-02, -2.725e-02, 8.9939e-03, -1.1182e-03, 0.0),
    11: (-20.0, 1.6361e-01, -3.2934e-01, 3.0225e-01, -1.7372e-01, 6.0584e-02, -1.142e-02, 8.7742e-04),
    12: (-9.8487, -1.9881e-01, 1.1342e-02, 2.1691e-02, -8.9349e-03, 2.488e-03, -2.6153e-04, -3.04e-05),
    13: (-0.78771, -2.6539e-01, 1.3289e-01, -5.78e-02, 1.7701e-02, -3.4036e-03, 3.6421e-04, -1.6662e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10338355B2/embodiment-5")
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
